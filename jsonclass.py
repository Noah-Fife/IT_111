#This imports the Json Library
import json
# Here we define our data that we want to input into the json file, structured with new lines on each section
data1 = {

        'Name': 'Jade Fletcher',
        'Age': 24,
        'city': 'New York, NY',
        'interests': ['Gaming', 'Baseball', 'Cooking'],
        'is_student': False
}
# This is the function that tells the program to open a Json file known as "Data1.json" in write mode (W) We dump the data into the json file
# with a line indent of 4 so it looks clean to read. After the function has completed we print "data has been written to
# data1.json" in the shell.
with open('data1.json','w') as json_file:
    
    json.dump(data1,json_file,indent=4)
    
print("Data has been written to data1.json")



# This is the function that opens the data1.json file, and is specified has a json file. We load the data on the next line
# as a json file then print to the console "Sucessfully able to read data1.json" and "loaded_data" so we know it is working
with open('data1.json','r') as json_file:
    
    loaded_data = json.load(json_file)   

print("Sucessfully able to read data1.json")
print(loaded_data)


# This function adds a new section to the table, in this case being age and modified secret hobby
loaded_data['age'] = 24 #<-ints
loaded_data['interests'].append('Secret Hobby')

#This then immedately removed the secret hobby and turns it back into interests.
loaded_data['interests'].remove('Secret Hobby')

# This reopens the json file in write mode (W) and saves all the updated data in the dictionary as well as the age key we
# created in the function above. We then tell the script to print to console that the data has been re-written
with open('data1.json','w') as json_file:
    
    json.dump(loaded_data,json_file,indent=4)
    
print("Data has been re-written to data1.json")
