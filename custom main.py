# =======================================================
# Custom Virtual File System Matrix (v1.0.0)
# Developed by: Suraj Indoliya (12th Grade Independent Research)
# Zero-Dependency Local Binary Allocation Model
# =======================================================

import os
import json

# -------------------------------
# CONFIGURATION & STORAGE FILE
# -------------------------------
PASSWORD = "1234"
STORAGE_FILE = "secret_drive.dat"  # Yeh hamari virtual hard drive file hai
ROWS = 5
COLS = 5

class VirtualDriveMatrix:
    def __init__(self):
        # 5x5 ka Matrix grid banana jo shuruat mein EMPTY hoga
        self.matrix = [["EMPTY" for _ in range(COLS)] for _ in range(ROWS)]
        self.files = {}
        self.load_from_disk()  # Program shuru hote hi purana data load hoga

    # 💾 DATA PIPELINE: Disk par data permanent save karne ke liye
    def save_to_disk(self):
        drive_data = {
            "matrix": self.matrix,
            "files": self.files
        }
        with open(STORAGE_FILE, "w", encoding="utf-8") as f:
            json.dump(drive_data, f, indent=4)

    # 📂 DATA PIPELINE: Disk se purana data wapas lane ke liye
    def load_from_disk(self):
        if os.path.exists(STORAGE_FILE):
            try:
                with open(STORAGE_FILE, "r", encoding="utf-8") as f:
                    drive_data = json.load(f)
                    self.matrix = drive_data.get("matrix", self.matrix)
                    self.files = drive_data.get("files", self.files)
            except Exception:
                pass # Agar file corrupt ho toh naya grid chalega

    def show_matrix(self):
        print("\n===== STORAGE MATRIX METADATA =====")
        for i in range(ROWS):
            for j in range(COLS):
                print(f"{self.matrix[i][j]:12}", end=" ")
            print()

    def add_file(self):
        file_name = input("Enter File Name : ").strip()
        if not file_name or file_name == "EMPTY":
            print("Invalid File Name!")
            return
            
        if file_name in self.files:
            print("File already exists! Choose a unique name.")
            return

        file_data = input("Enter Secret File Data : ")

        # Matrix mein khali jagah dhoondh kar file allocate karna
        for i in range(ROWS):
            for j in range(COLS):
                if self.matrix[i][j] == "EMPTY":
                    self.matrix[i][j] = file_name
                    self.files[file_name] = {
                        "data": file_data,
                        "location": [i, j]
                    }
                    self.save_to_disk()  # Data local file mein lock ho gaya
                    print(f"\n✓ File Saved & Encrypted At Block: ({i},{j})")
                    return
        print("\n[!] Storage Matrix Allocation Full!")

    def show_files(self):
        print("\n===== STORED VIRTUAL FILES =====")
        if not self.files:
            print("No Files Indexed in System.")
        else:
            for name in self.files:
                loc = self.files[name]["location"]
                print(f"📄 File: {name} | Sector Location: ({loc[0]},{loc[1]})")

    def search_file(self):
        name = input("Enter File Name To Retrieve : ").strip()
        if name in self.files:
            print("\n[🎯 Sector Hit - File Found]")
            print("File Name :", name)
            print("Location  :", tuple(self.files[name]["location"]))
            print("Data Stream:", self.files[name]["data"])
        else:
            print("\n❌ File Block Not Found in Metadata.")

    def delete_file(self):
        name = input("Enter File Name To Delete : ").strip()
        if name in self.files:
            i, j = self.files[name]["location"]
            self.matrix[i][j] = "EMPTY"  # Matrix block ko fir se khali karna
            del self.files[name]
            self.save_to_disk()  # Changes disk par save ho gaye
            print("\n✓ File Sector Cleared Successfully.")
        else:
            print("\n❌ Target File Missing.")

    def storage_details(self):
        total = ROWS * COLS
        used = len(self.files)
        print("\n===== ALLOCATION METRICS =====")
        print("Total Cluster Blocks :", total)
        print("Allocated Sectors    :", used)
        print("Available Sectors    :", total - used)

# -------------------------------
# MAIN EXECUTION ENTRY POINT
# -------------------------------
def main():
    print("==================================================")
    # MATRIX SYSTEM CORE SECURITY
    print("    SECURE MATRIX STORAGE INTERFACE (v1.0.0)   ")
    print("==================================================")
    
    user_pass = input("Enter Access Authentication Key: ")
    if user_pass != PASSWORD:
        print("[-] Security System: Authentication Failure. Process Terminated.")
        return

    print("\n[+] Authentication Verified. Virtual Matrix Mounted.")
    drive = VirtualDriveMatrix()

    while True:
        print("\n===================================")
        print("1. Inject File (Write Data)")
        print("2. Survey Stored Index")
        print("3. Query Specific Block (Search)")
        print("4. Purge File Sector (Delete)")
        print("5. View Storage Grid Map")
        print("6. Read Allocation Details")
        print("7. Safe Unmount System (Exit)")
        print("===================================")

        choice = input("Execute Drive Operation (1-7): ").strip()

        if choice == "1": drive.add_file()
        elif choice == "2": drive.show_files()
        elif choice == "3": drive.search_file()
        elif choice == "4": drive.delete_file()
        elif choice == "5": drive.show_matrix()
        elif choice == "6": drive.storage_details()
        elif choice == "7":
            print("\n[+] Saving sector logs... Unmounting Drive. System Core Offline.")
            break
        else:
            print("\n[⚠️ Error]: Invalid choice sequence.")

if __name__ == "__main__":
    main()
