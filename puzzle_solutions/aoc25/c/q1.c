#include <stdio.h>
#include <stdlib.h>

FILE* openFile(char str[]) {
    FILE *file = fopen(str, "r");
    if (file == NULL) {
        exit(EXIT_FAILURE);
    }
    return file;
}

void part1() {
    FILE *file = openFile("puzzle_input/input1.txt");
    char line[8];

    int DIAL_SIZE = 100;

    int num_zeros = 0;
    int cursor = 50;

    while (fgets(line, sizeof(line), file)) {
        char dir = line[0];
        int magnitude = atoi(&line[1]);

        if (dir == 'L') {
            magnitude *= -1;
            cursor += magnitude;
            cursor = ((cursor % DIAL_SIZE) + DIAL_SIZE) % DIAL_SIZE;
        } else {
            cursor = (cursor + magnitude) % DIAL_SIZE;
        }

        if (cursor == 0) {
            num_zeros += 1;
        }
    }

    fclose(file);

    printf("Number of zeroes: %d\n", num_zeros);
}

void part2() {
    FILE *file = openFile("puzzle_input/input1.txt");
    char line[8];

    int DIAL_SIZE = 100;

    int num_zeros = 0;
    int cursor = 50;

    while (fgets(line, sizeof(line), file)) {
        char dir = line[0];
        int magnitude = atoi(&line[1]);
        int movement;

        if (dir == 'L') {

            if (cursor != 0) {
                cursor = 100 - cursor;
            }

            movement = cursor + magnitude;
            num_zeros += movement / DIAL_SIZE;
            cursor = movement % DIAL_SIZE;

            if (cursor != 0) {
                cursor = 100 - cursor;
            }
        } else {
            movement = cursor + magnitude;
            num_zeros += movement / DIAL_SIZE;
            cursor = movement % DIAL_SIZE;
        }
    }
    
    fclose(file);

    printf("Number of zeroes: %d\n", num_zeros);
}

int main() {

    part1();
    part2();
    
    return 0;
}



