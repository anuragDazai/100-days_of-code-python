#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp



PLACE_HOLDER = "[name]"

class Reading:
    def __init__(self):
        # Read the entire letter template into a single string to prevent modification
        with open("Day 24/Mail Merge Project Start/Input/Letters/starting_letter.txt", "r") as letter_file:
            self.letter_template = letter_file.read()
            # print(self.letter_template)
            
        # Read the list of names
        with open("Day 24/Mail Merge Project Start/Input/Names/invited_names.txt", "r") as names_file:
            self.names_list = names_file.readlines()
            # print(self.names_list)

    def generate_and_save_letters(self):
        # Loop through each name in the list
        for name in self.names_list:
            # 1. Clean the name by removing leading/trailing whitespace and newlines
            clean_name = name.strip()
            # print(clean_name)
            
            # 2. Create a new, personalized letter by replacing the placeholder
            # This uses the original, unmodified template for each person
            new_letter_content = self.letter_template.replace(PLACE_HOLDER, clean_name)
            # print(new_letter_content)
            
            # 3. Save the completed letter to a new file
            # The filename is created from the cleaned name
            with open(f"Day 24/Mail Merge Project Start/Output/ReadyToSend/letter_for_{clean_name}.txt", "w") as output_file:
                output_file.write(new_letter_content)
        
        # print("Letters have been generated and saved.")

# --- How to run the code ---
mail_merge = Reading()
mail_merge.generate_and_save_letters()