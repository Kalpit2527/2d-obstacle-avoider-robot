import matplotlib.pyplot as plt
import matplotlib.patches as patch 
import numpy as np
import math as m

class Obstacle_avoider:
    '''Simulates a bot which reach the target
        avoiding obstacles in its path'''
    def __init__(self,position,orien):
        self.position=position
        self.orien=orien
        x=[self.position[0]]
        y=[self.position[1]]
        angles=[self.orien]
        self.x=x
        self.y=y
        self.angles=angles
    def obstacle(self,corner,width,height):
        # Creates rectangular obstacle
        self.corner=corner
        self.width=width
        self.height=height
    def target(self,targ):
        # Target point
        targ=np.array(targ)
        self.corner=np.array(self.corner)
        # Checks whether target lies within obstacle or not
        if (targ >= self.corner).all() and (targ <= self.corner+np.array([self.width,self.height])).all():
            self.targ=targ
            print(self.targ)
            print('Target lies within obstacle')
        else:
            self.targ=targ
    def view_setup(self):
        #Creates environment for robot
        fig,ax=plt.subplots()
        ax.scatter(self.position[0],self.position[1],color='green')
        ax.scatter(self.targ[0],self.targ[1],color='purple')
        ax.text(self.targ[0],self.targ[1],'Target',fontweight='bold')
        rect = patch.Rectangle(tuple(self.corner),self.width,self.height,facecolor='red',edgecolor='black')
        ax.add_patch(rect)
        ax.set_xlim(0,5*(self.corner[0]+self.width))
        ax.set_ylim(0,5*(self.corner[1]+self.height))
        ax.grid(True)
        plt.axis('equal')
        plt.show()

    def find(self):
        # Defines path without going through obstacle
        while (self.position != self.targ).any() :
            self.position=np.array(self.position)
            x_dist=(self.targ[0]-self.position[0])
            y_dist=(self.targ[1]-self.position[1])
            minimum=min(abs(x_dist),abs(y_dist))

            if (minimum==x_dist and x_dist!=0) or (y_dist==0 and x_dist!=0):
                print(self.position,x_dist)
                while x_dist!=0:
                    if ((self.position+1) < self.corner).any() or ((self.position+1) > self.corner+np.array([self.width,self.height])).any():
                        update=self.position+np.array([np.sign(x_dist),0])
                        self.position=update
                        x_dist=(self.targ[0]-self.position[0])
                        y_dist=(self.targ[1]-self.position[1])
                        print('going x',self.position,x_dist,y_dist)
                        if x_dist==0:
                            self.x.append(self.position[0])
                            self.y.append(self.position[1])
                            self.angles.append(90 if np.sign(y_dist)==1 else 270)
                    else:  
                        # For turning point & orientation
                        self.x.append(self.position[0])
                        self.y.append(self.position[1])
                        self.angles.append(90) 
                        # Position update
                        update=self.position+np.array([0,self.height])
                        self.position=update                                               
                        x_dist=(self.targ[0]-self.position[0])
                        y_dist=(self.targ[1]-self.position[1])
                        print('x obstacle',self.position,x_dist)
                        # For reached point & orientation
                        self.x.append(self.position[0])
                        self.y.append(self.position[1])
                        self.angles.append(0 if np.sign(x_dist)==1 else 180) 

            elif (minimum==y_dist and y_dist!=0) or (x_dist==0 and y_dist!=0):
                print(self.position,x_dist)
                while y_dist!=0:
                    if ((self.position+1) < self.corner).any() or ((self.position+1) > self.corner+np.array([self.width,self.height])).any():
                        update=self.position+np.array([0,np.sign(y_dist)])
                        self.position=update                                               
                        x_dist=(self.targ[0]-self.position[0])
                        y_dist=(self.targ[1]-self.position[1])
                        print('going y',self.position,x_dist,y_dist)
                        if y_dist==0:
                            self.x.append(self.position[0])
                            self.y.append(self.position[1])
                            self.angles.append(0 if np.sign(x_dist)==1 else 180)
                    else:
                        # For turning point & orientation
                        self.x.append(self.position[0])
                        self.y.append(self.position[1])
                        self.angles.append(0)
                        # Position update
                        update=self.position+np.array([self.width,0])
                        self.position=update                        
                        x_dist=(self.targ[0]-self.position[0])
                        y_dist=(self.targ[1]-self.position[1])
                        print('y obstacle',self.position,x_dist,y_dist)
                        # For reched point & orientation
                        self.x.append(self.position[0])
                        self.y.append(self.position[1])
                        self.angles.append(90 if np.sign(y_dist)==1 else 270) 
        print('reached')
            
    
    def print_path(self):
        # Path creator of robot
        fig,ax=plt.subplots()
        ax.scatter(self.x[0],self.y[0],color='green')
        ax.scatter(self.targ[0],self.targ[1],color='purple')
        ax.text(self.targ[0],self.targ[1],'Target',fontweight='bold')
        ax.text(self.x[0],self.y[0],'Start',fontweight='bold')
        rect = patch.Rectangle(tuple(self.corner),self.width,self.height,facecolor='red',edgecolor='black')
        ax.add_patch(rect)
        ax.set_xlim(0,5*(self.corner[0]+self.width))
        ax.set_ylim(0,5*(self.corner[1]+self.height))
        ax.plot(self.x,self.y)
        magnitude=0.2
        ax.quiver(self.x,self.y,magnitude*np.cos(np.radians(self.angles)),magnitude*np.sin(np.radians(self.angles)),angles='xy')
        ax.grid(True)
        plt.axis('equal')
        plt.show()