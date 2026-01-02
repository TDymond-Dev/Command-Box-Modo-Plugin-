# python

import json
import os
class Json:
    def __init__(self, path):
        super(Json, self).__init__()
        self.path = path

    def load(self):
        if not self.__file_exists() or self.__file_empty():
            return [], False

        with open(self.path) as user_file:
            file_contents = user_file.read()

        parsed_json = json.loads(file_contents)
        return parsed_json, True

    def save(self, data):
        if not self.__file_exists():
            self.__write()

        self.__write(data)

    def __file_exists(self):
        return os.path.isfile(self.path)

    def __file_empty(self):
        return os.stat(self.path).st_size == 0

    def __write(self, data=None):
        with open(self.path, 'w') as outfile:
            json.dump(data, outfile)