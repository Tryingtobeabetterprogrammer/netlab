import random
import math

X = [
    [0, 0],
    [0, 1],#dataset
    [1, 0],
    [1, 1]
]

Y = [
    0,
    1,#dataset
    1,
    0
]


def sigmoid(x):
    return 1 / (1 + math.exp(-x)) 
        # sigmoid=1/1+e^-x
w11 = random.uniform(-1, 1)
w21 = random.uniform(-1, 1)

w12 = random.uniform(-1, 1)
w22 = random.uniform(-1, 1)

u1 = random.uniform(-1, 1)
u2 = random.uniform(-1, 1)

b1 = random.uniform(-1, 1)
b2 = random.uniform(-1, 1)

c = random.uniform(-1, 1)#output bais value 
for epoch in range(10000):
    for i in range(4):
        x1=X[i][0]
        x2=X[i][1]
        print('x1',x1,'x2',x2)
        z1=(x1*w11+x2*w21)+b1
        h1=sigmoid(z1)
        z2=(x1*w12+x2*w22)+b2
        h2=sigmoid(z2)

        z=h1*u1+h2*u2+c
        output=sigmoid(z)
        y=Y[i]

        print('h1',h1)
        print('h2',h2)
        print('output',output)
        print('actual',y)
        e=output-y#error :How wrong am I?
        print('error',e)

        s_d=output*(1-output)#sigmoid_Derivative:If I change this neuron a little, how much will its output change?and delta and delta_output are same 
        print("derviation:",s_d)

        delta=e*s_d#delta:How much should THIS neuron be adjusted?
        print('delta:',delta)
        l_r=0.1
        u1 = u1 - l_r * delta * h1
        u2 = u2 - l_r * delta * h2
        c  = c  - l_r * delta
        print('u1',u1)
        print('u2',u2)
        print('c',c)

        delta_h1=delta*u1*h1*(1-h1)
        print('delta_h1:',delta_h1)#we use this to update the weight of the neurons so tht the blam is on the h1 not on the u1 because we are updating the u1 ,this is to update the h1 
        delta_h2=delta*u2*h2*(1-h2)
        print('delta_h2',delta_h2)

        w11=w11-(l_r*delta_h1*x1)
        w12=w12-(l_r*delta_h1*x2)
        b1=b1-l_r*delta_h1

        w21=w21-(l_r*delta_h2*x1)
        w22=w22-(l_r*delta_h2*x2)
        b2=b2-l_r*delta_h2
print("\nTesting after training")

x1=int(input('enter you binary:'))
x2=int(input('enter the x2:'))
z1 = (x1*w11 + x2*w21) + b1
h1 = sigmoid(z1)
z2 = (x1*w12 + x2*w22) + b2
h2 = sigmoid(z2)
z = h1*u1 + h2*u2 + c
output = sigmoid(z)

if output<0.5:
    output=0
else:
    output=1

print(x1, x2, "->", output)