programming_dictionary = {                   #{key:value}
    "Bug": "An error",
    "Function": "Piece of code that can be called over and over again.",
}
print(programming_dictionary["Function"])         #write the key correctly

programming_dictionary["Loop"] = "Doing something over and over again"

programming_dictionary["Bug"] = "An error in a program that prevents the program from running as expected."
print(programming_dictionary)

#empty_dict = {}

#wipe an existing dictionary
#programming_dictionary = {}


#loop through dictionary
for key in programming_dictionary:
    print(key)
    print(programming_dictionary[key])

    