import sys
import requests
from io import BytesIO
from zipfile import ZipFile
import os
import shutil

def clear_ruleset_dir():
    folder = 'rulesets'
    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)
        try:
            if os.path.isfile(file_path) or os.path.islink(file_path):
                os.unlink(file_path)
            elif os.path.isdir(file_path):
                shutil.rmtree(file_path)
        except Exception as e:
            print('Failed to delete %s. Reason: %s' % (file_path, e))

def extract_rulesets(version):
    url = f"https://github.com/pmd/pmd/archive/refs/tags/pmd_releases/{version}.zip"
    response = requests.get(url)
    
    if response.status_code == 200:
        ruleset_zip = ZipFile(BytesIO(response.content))
    else:
        print("Error:", response.status_code)
        exit(1)

    clear_ruleset_dir()

    for file in ruleset_zip.namelist():
        if 'pmd-apex/src/main/resources/category/apex/' in file:
            ruleset_zip.getinfo(file).filename = 'rulesets/'+file.split('pmd-apex/src/main/resources/category/apex/')[1]
            ruleset_zip.extract(file)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print(f'Usage: {sys.argv[0]} VERSION')
        exit(1)
    
    extract_rulesets(sys.argv[1])
    