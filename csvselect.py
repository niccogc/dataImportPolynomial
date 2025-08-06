import os
import pandas as pd
import shutil

def move_large_csv_files(source_folder, destination_folder):
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    moved_files = []
    for filename in os.listdir(source_folder):
        if filename.endswith('.csv'):
            source_path = os.path.join(source_folder, filename)
            try:
                df = pd.read_csv(source_path)
                if len(df) > 50:
                    destination_path = os.path.join(destination_folder, filename)
                    shutil.move(source_path, destination_path)
                    moved_files.append(filename)
            except Exception as e:
                pass

    return moved_files

# Example usage:
# source = 'my_data_folder'
# destination = 'large_csv_files'
# files_moved = move_large_csv_files(source, destination)
# print(f"Moved the following files: {files_moved}")
source = 'data/csv'
destination = 'data/longcsv'
move_large_csv_files(source, destination)
