from configparser import ConfigParser
import os
# config = ConfigParser()
# config.read('config.ini')
# config.get("basic info","browsername")
# print(config.get("basic info","browsername"))
# print(config.get("basic info","url"))
# print(config.get("mobile","executionOS"))


def readConfig(section,key):
    config = ConfigParser()
    config.read('../testData/config.ini')
    return config.get(section, key)

#print(readConfig("basic info","browsername"))
