import os

folder_path = input("Enter folder path: ")
prefix = input("Enter new file name prefix: ")

try:
    files = os.listdir(folder_path)

    log_file = open("log.txt", "w")

    count = 1

    for file in files:

        old_path = os.path.join(folder_path, file)

        if os.path.isfile(old_path):

            extension = os.path.splitext(file)[1]

            new_name = f"{prefix}_{count}{extension}"

            new_path = os.path.join(folder_path, new_name)

            os.rename(old_path, new_path)

            message = f"Renamed {file} to {new_name}\n"

            print(message)

            log_file.write(message)

            count += 1

    log_file.close()

    print("All files renamed successfully!")

except Exception as e:
    print("Error:", e)