from robot_and_setup import Obstacle_avoider

r2=Obstacle_avoider([3,5],0)
r2.obstacle([7,7],4,2)
r2.target([8,11])
r2.view_setup()
r2.find()
r2.print_path()