from slugs import slugs
from time import sleep
from os import system
from rjson import rjson
import json
import requests
import webbrowser

compat_store = rjson.store("mods-compat")
incompat_store = rjson.store("mods-incompat")
misc_store = rjson.store("mods-settings")

target_version = "26.3"
target_loader = "fabric"

base_url = "https://api.modrinth.com/v2"

def clear():
    system("clear")

class ModManager:
    def __init__(self):
        if not compat_store.exists(): compat_store.save({"mods":[]})
        if not incompat_store.exists(): incompat_store.save({"mods":[]})
        if not misc_store.exists(): misc_store.save({"loader": "fabric","version": "26.4"})
        
        self.compatible = compat_store.load()["mods"]
        self.incompatible = incompat_store.load()["mods"]
        self.version = misc_store.load()["version"]
        self.loader = misc_store.load()["loader"]
    
    def update_compatibility(self):
        self.compatible = []
        self.incompatible = []
        
        response = requests.get(
            f"{base_url}/projects",
            params={"ids": json.dumps(slugs)}
        )
        response.raise_for_status()
        
        projects = response.json()
        
        for i, project in enumerate(projects):
            clear(); print(f"{i}/{len(slugs)}"); sleep(0.05)
            entry = {"title":project["title"], "slug":project["slug"], "id":project["id"], "detail":{"version":self.version if self.version in project["game_versions"] else None, "loader":self.loader if self.loader in project["loaders"] else None}}
            
            if self.loader in project["loaders"] and self.version in project["game_versions"]:
                yes = True; self.compatible.append(entry)
            else:
                yes = False; self.incompatible.append(entry)
        clear(); compat_store.save({"mods":self.compatible}); incompat_store.save({"mods":self.incompatible})
        self.display_mods()
    
    def display_mods(self):
        clear(); print(f"[All Mod Compatibility]  [Ver: {self.version}]  [Loader: {self.loader}]")

        try:
            max_title = max(len(project["title"]) for project in self.incompatible)
        except ValueError:
            max_title = 0
        
        for i, project in enumerate(self.compatible):
            print(f"\t[{i+1}] - {project['title']}"); sleep(0.05)
        for i, project in enumerate(self.incompatible):
            print(f"\t[{i+len(self.compatible)+1}] - "f"{project['title']:<{max_title}} - INCOMPATIBLE"); sleep(0.05)
        print(f"\tTotal: "f"{"":<{max_title}}   {f"{len(self.compatible)}/{len(self.compatible)+len(self.incompatible)}"}")
        input("\n\n[Enter to continue]")
        
    def download_mods(self):
        for project in self.compatible:
            response = requests.get(
                f"{base_url}/project/{project["id"]}/version",
                params={
                    "loaders": json.dumps([self.loader]),
                    "game_versions": json.dumps([self.version])
                }
            )
            response.raise_for_status()
            version = response.json()
            webbrowser.open(version[0]["files"][0]["url"])
            print(f"Downloading {project["slug"]}")
        print("Success!")
        input("[Enter to continue]")
    
    def edit(self):
        clear()
        self.version = input(f"Version (curr. {self.version}): ")
        self.loader = input(f"Loader (curr. {self.loader}): ")
        misc_store.save({"loader":self.loader,"version":self.version})
    
    def menu(self):
        while True:
            clear()
            print(f"[Main Menu]  [Ver: {self.version}]  [Loader: {self.loader}]")
            print("\t[1] - Update Compatability\n\t[2] - Display all mods\n\t[3] - Download compatible mods\n\n\t[4] - Change settings\n\t[5] - Quit")
            match int(input("> ")):
                case 1: self.update_compatibility()
                case 2: self.display_mods()
                case 3: self.download_mods()
                case 4: self.edit()
                case 5: quit()
                case _: print("Invalid")

manager = ModManager()
manager.menu()