import math

def ball_collide(ball1, ball2):
    x1, y1, r1 = ball1
    x2, y2, r2 = ball2

    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

    return distance <= (r1 + r2)

b1 = (0, 0, 5)   # x=0, y=0, radius=5
b2 = (6, 0, 3)   # x=6, y=0, radius=3

print("Are they colliding?", ball_collide(b1, b2))
