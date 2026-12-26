def get_curseforge_version_url(mod_id, version_int): # remember version_int is some arbitrary number and NOT something simple
    return f"https://www.curseforge.com/api/v1/mods/{mod_id}/files?pageIndex=0&pageSize=1&sort=dateCreated&gameVersionId={version_int}&gameFlavorId=4&removeAlphas=true"

def get_curseforge_download_url(version_id, filename):
    return f"https://mediafilez.forgecdn.net/files/{str(version_id)[:5]}/{str(version_id)[5:]}/{filename}"