current_options = []
current_options_2 = []
for number in range(100,1000):
    if number % 11 == 0:
        current_options.append(str(number))
for item in current_options:
    if (int(item[0]))**2 + (int(item[1]))**2 + (int(item[2]))**2 == int(item)/11 :
        current_options_2.append(str(item))
print(current_options_2)




def prop_divisors (n):
    divisor_list = []
    for i in range (1, n ):
        if n%i == 0 :
            divisor_list.append(i)
    return divisor_list
        
l = []
for n in range(100,1000):
    if sum(prop_divisors(n)) == 2*n :
        l.append(n)
print (l)

import random
rand_int = random.randint (0,100)
print("I am thinking of a number of 0 to 100 inclusive. What do you think it is?")
guess = int(input("Enter your good guess"))
count = 1
while guess != rand_int:
    if guess < rand_int:
        print ("Sorry" , guess, "is too low. Try again.")
    else:
        print ("Sorry" , guess , "is too high. Try again.")
    guess = int(input("Enter your next guess"))
    count +=1
print ("Good Job !" ,guess, "is my number. It took you" ,count, "tries.")


    



    
    
        
