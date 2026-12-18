import os
import json
import logging

def main():
    logging.basicConfig(level = logging.INFO)
    get_logger = logging.getLogger(__name__)
    emp_dict = {"name": "John Doe", "age": 30, "city": "New York"}

    emp_dict_json = json.dumps(emp_dict)
    city = emp_dict.get("city")

    get_logger.info(f"City: {city}")
    get_logger.info(f"Employee Dictionary (JSON): {emp_dict_json}")
    get_logger.info(f"age:{emp_dict['age']}")

    os.environ["EMP_DICT_JSON"] = emp_dict_json

    get_logger.info(f"Environment Variable EMP_DICT_JSON: {os.getenv('EMP_DICT_JSON')}")

if __name__ == "__main__":
    main()
