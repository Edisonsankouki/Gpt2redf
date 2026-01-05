from spikeNet import detspike
from seizure import supervised
from sleep import sleep
from report import Report_generation
import argparse


def main():
    parser = argparse.ArgumentParser(description='Process EDF file with selected model.')
    parser.add_argument('model', type=str, help='Select the model: detspike, seizure, sleep, Report_generation')
    parser.add_argument('edf_path', type=str, help='Path to the EDF file')
    args = parser.parse_args()

    model_name = args.model
    edf_path = args.edf_path

    if model_name == 'detspike':
        detspike(edf_path)
    elif model_name == 'seizure':
        supervised(edf_path)
    elif model_name == 'sleep':
        sleep(edf_path)
    elif model_name == 'Report_generation':
        Report_generation(edf_path)
    else:
        print("Invalid model name. Please choose from detspike, supervised, sleep, Report_generation.")


if __name__ == "__main__":
    main()