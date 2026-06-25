from ruamel.yaml import YAML
import sys

yaml = YAML()
try:
    with open('Shobit_Kumar_CV_Final.yaml', 'r') as f:
        data = yaml.load(f)
    print("YAML is valid.")
    with open('validation_result.txt', 'w') as f:
        f.write("YAML is valid.\n")
        f.write(str(list(data['cv']['sections'].keys())))
except Exception as e:
    with open('validation_result.txt', 'w') as f:
        f.write(f"YAML error: {e}")
    sys.exit(1)
