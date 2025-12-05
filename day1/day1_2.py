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
            tempDialPos = dialPos + rotations[i].mag
            dialPos = tempDialPos % 100
            password = password + tempDialPos // 100
        elif rotations[i].dir == 'L': #left rotation
            if dialPos == 0 :   #offsets over counting when a left rotation is made and the dial started at 0
                password -= 1
            tempDialPos = dialPos - rotations[i].mag
            dialPos = 100 - ( (-1 * tempDialPos) % 100)
            if tempDialPos <= 0:
                password = password + ((-1 * tempDialPos) // 100) + 1
            if dialPos == 100:
                dialPos = 0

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