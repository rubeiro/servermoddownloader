from pathlib import Path
import json, logging

base = Path(__file__).parent
jbase = base/"json"
jbase.mkdir(parents=True, exist_ok=True)

log_folder = base/"log"
log_folder.mkdir(parents=True, exist_ok=True)
log_file = log_folder/"rjson.log"
logging.basicConfig(filename=log_file, level=logging.INFO)
logger = logging.getLogger(__name__)

def clear_file():
    with open(log_file, "w") as file:
        file.write("") # clears log file

class store:
    """Simplified JSON datastore module"""
    def __init__(self, filename:str, clear_log:bool=True) -> None:
        self.filename = filename
        if clear_log:
            clear_file()
    def set_filename(self, filename:str) -> None:
        """Sets the default filename.
        Args:
            filename (str): Filename."""
        self.filename = filename
    def clear_log(self):
        """Completely clear the log file (debug)"""
        clear_file()
    def save(self, d:dict) -> None:
        """Overwrites json file with dictionary.
        Args:
            d (dict): Dictionary to overwrite"""
        try:
            d = dict(d)
            with open(f"{jbase/self.filename}.json", "w+", encoding="utf-8") as file:
                json.dump(d, file, indent=4)
        except TypeError as e:
            logger.log(level=logging.WARNING, msg=e, exc_info=True)
            return
    def load(self) -> dict:
        """Load a JSON file as dictionary."""
        try:
            with open(f"{jbase/self.filename}.json", "r", encoding="utf-8") as file:
                return json.load(fp=file)
        except FileNotFoundError or json.JSONDecodeError as e:
            logger.log(level=logging.WARNING, msg=e, exc_info=True)
            return {}
    def exists(self) -> bool:
        """Checks if the json file exists."""
        return Path(f"{jbase/self.filename}.json").exists()