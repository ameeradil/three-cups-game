# import the shuffle function
from random import shuffle


# the shuffle function
def shuffle_list(mylist):
    shuffle(mylist)
    return mylist


# the guess user input function
def user_guess():

    guess=''

    guess= input('choose only a number as index between 0,1,2')

    return int(guess)


# the combine function
def check_user(mylist,guess):
    if mylist[guess] == 'O':
        print('correct')
    else:
        print(':( Wrong guess!! Try again')



# the logic and the test all assignment:

# the list
mylist=[' ',' ','O']

# run the shuffle function
shuffled_list= shuffle_list(mylist)

# run the user guess function
guess= user_guess()

# combine the two functions 
check_user(shuffled_list,guess)


