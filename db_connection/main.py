from file1 import createTable, insertData, updateData, selectData


choice = int(input("Press 1 : Create table\nPress 2: Insert data\nPress 3: Update data\nPress 4: Display Data"))

try:
    if choice == 1:
        createTable()

    elif choice == 2:
        insertData()

    elif choice == 3:
        updateData()

    elif choice == 4:
        selectData()

    else:
        print("Invalid choice")

except Exception as e:
    print(f"{e}")