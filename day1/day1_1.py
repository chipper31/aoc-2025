import time

#defining the class for a single rotation object
class Rotation:
    def __init__(self, dir, mag):
        self.dir = dir
        self.mag = mag

def main():
    f = open("input.txt")
    input = f.read()
    rotations = []


    #creats the Rotaion object for each roation and then appends it to an array of Rotation objects
    for i in range(0,4753):
        index = input.find("\n")
        rotations.append(Rotation(input[0], int(input[1:index])))
        input = input[index + 1:]

    dialPos = 50
    password = 0

    for i in range(0,len(rotations)):

        if rotations[i].dir == 'R': #right rotation
            dialPos = dialPos + (rotations[i].mag % 100)
            if dialPos > 99:
                dialPos = dialPos - 100
        elif rotations[i].dir == 'L': #left rotation
            dialPos = dialPos - (rotations[i].mag % 100)
            if dialPos < 0:
                dialPos = dialPos + 100
            
        if dialPos == 0:
            password += 1

        #print(rotations[i].dir + str(rotations[i].mag))
        #print(dialPos)

    print(password)

if __name__ == "__main__":
    times = []

    for _ in range(50):
        start = time.perf_counter()
        main()
        end = time.perf_counter()
        times.append((end - start) * 1000) # convert to ms

    print(f"Average time: {sum(times)/len(times):.3f} ms")
    print(f"Fastest: {min(times):.3f} ms")
    print(f"Slowest: {max(times):.3f} ms")

