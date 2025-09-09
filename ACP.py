file = open('saanvi.txt','r')
print("Reading first line...")
print(file.readline())
file.close()

print("Do you want it to be " \
"1.Updated" \
"2.Deleted" \
"3.Appended" \
"4.Exited")

choice = int(input("Enter your choice: "))

if choice == 1:
    file = open('saanvi.txt','w')
    data = input("Enter the data to be updated: ")
    file.write(data)
    file.close()
    print("File updated successfully.")

elif choice == 2:
    import os
    os.remove('saanvi.txt')
    print("File deleted successfully.")

elif choice == 3:
    file = open('saanvi.txt','a')
    data = input("Enter the data to be appended: ")
    file.write(data)
    file.close()
    print("Data appended successfully.")

elif choice == 4:
    print("Exited successfully.")