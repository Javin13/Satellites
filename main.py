import pgzrun   
import random #importing pgzrun and random so we can use its functions which are randint and pgzrun.go
import time

WIDTH = 750
HEIGHT = 550 #We use the height and the width so we can draw the size of the background we want which is 'space'


TITLE = "Satellites in Space" 
satellites = [] #We need a list because it saves time since we need to draw 8 satellites.
start_time = 0 

def create_satellite(): #We use the function create_satellite to create 8 satellites
    global start_time, satellites
    for satellite in range(8): #We use the for loop to repeat the process of making a satellite 8 times
        satellite = Actor("satellite") #To Create the satellites
        satellite.pos = random.randint(0,700), random.randint(100,500) #We give a certain length and width which the satellites must randomly choose within.
        satellites.append(satellite) #We use the append function to the satellite to our satellites list
    start_time = time.time()
    print(start_time)   

next_satellite = 0 #This is the number of satellites  
lines = [] #

def on_mouse_down(pos): #We use this in-built function to show when the user clicks on the screen
    global next_satellite, lines #To make next_satellite global from local
    if next_satellite<8 : #Condition asking if the number of satellites is less than 8
        if satellites[next_satellite].collidepoint(pos): #Detects if the user's mouse clicks in the interactive space
            if next_satellite>0: #Condition is asking if the number of satellites is more than 0
                lines.append((satellites[next_satellite-1].pos,satellites[next_satellite].pos)) #Making sure the first satellite on collides with second and so on
            next_satellite = next_satellite+1 
        else:
            lines = [] #If not the list will be empty   
            next_satellite = 0 #And the number of satellites will be 0

end_time = 0

def draw(): #This is an inbuilt function which draws the satellites
    global end_time, satellites
    screen.blit("space",(0,0)) #This is making the background of where the satellites will go as space 
    number = 1 #
    for satellite in satellites: #For loop to make sure there is a number for the satellite and also making sure it is drawn
        satellite.draw() #Drawing the satellite 
        screen.draw.text(str(number), (satellite.x , satellite.y+15)) #Co-ordinates for the numbers
        number = number + 1 
    for line in lines:
        screen.draw.line(line[0],line[1],"red") #Draws the line connecting the satellites in red
    if next_satellite <= 8:
        end_time = time.time()
        subtraction = end_time-start_time
        rounded = round(subtraction,0)
        screen.draw.text("You took "+str(rounded)+" seconds",(30,30))
        

create_satellite() #Calls the create_satellite function
pgzrun.go() #Runs the program 