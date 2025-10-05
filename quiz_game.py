print('welcome to my computer quiz!')


playing = input("Do you want to play ?  ")
print(playing)


total=0

totalSum = 4


if playing != "yes":
    quit()


print("Okay!  Let's play :)")


answer = input("What does CPU stand for? ")

if answer == "central processing unit":
    print('Correct!')
    total  = total + 1 
else:
    print('Incorrect!')



answer = input("who was the first pokemon? ")
if answer == "rhydon":
    print('correct')
    total += 1
else:
    print('incorrect')



answer = input('what does gpu stands for? ')
if answer == "graphics processing unit":
    print("correct")
    total = total + 1
else:
    print('incorrect')

answer = input("what does ram stands for? ")
if answer == "random access memory":
    print('correct')
    total = total + 1
else:
    print('incorrect')

print(f"You got {total} outta {totalSum} correct")
