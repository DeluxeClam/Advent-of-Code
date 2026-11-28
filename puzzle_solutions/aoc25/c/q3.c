#include <stdio.h>
#include <stdlib.h>
#include <string.h>

FILE* openFile(char str[]) {
    FILE *file = fopen(str, "r");
    if (file == NULL) {
        exit(EXIT_FAILURE);
    }
    return file;
}

char find_max(char str[], int *index) {
    int max_digit = 0;
    *index = 0;

    for (int i=0; str[i] != '\0' && str[i] != '\n'; i++) {
        int current_digit = str[i];
        if (current_digit > max_digit) {
            max_digit = current_digit;
            *index = i;
        }
    }
    return (char)max_digit;
}

int find_max_in_range(
    char str[],
    char *digit, int *index,
    int start, int end) {

    int max_digit = -1;
    int max_index = -1;

    for (int i=start; i <= end; i++) {
        int current_digit = (int)str[i];
        if (current_digit > max_digit) {
            max_digit = current_digit;
            max_index = i;
        }
    }

    if (max_digit == -1) {
        return 0;
    }

    *digit = max_digit;
    *index = max_index;

    return 1;
}

long long max_joltage(char str[], const int num_digits) {

    long long joltage = 0;

    int line_len = strlen(str);
    if (str[line_len - 1] == '\n') {
        line_len--;
    }

    int start_index = 0;
    int end_index = line_len - num_digits;

    char output_value[64];
    output_value[num_digits] = '\0';
    int output_index = 0;

    while (end_index < line_len) {
        int index = -1;
        char max_digit;
        find_max_in_range(str, &max_digit, &index,
                            start_index, end_index);
        output_value[output_index] = max_digit;
        start_index = index + 1;
        end_index++;
        output_index++;
    }

    joltage = strtoll(output_value, NULL, 10);

    return joltage;

}



void part1() {
    FILE* input_file = openFile("puzzle_input/input3.txt");

    char line[128];
    const int NUM_DIGITS = 2;
    long long solution_output = 0;

    while (fgets(line, sizeof(line), input_file)) {

        long long joltage = max_joltage(line, NUM_DIGITS);
        solution_output += joltage;

    }

    fclose(input_file);

    printf("The total part 1 joltage is: %lld\n", solution_output);

}

void part2() {

    FILE* input_file = openFile("puzzle_input/input3.txt");

    char line[128];
    const int NUM_DIGITS = 12;
    long long solution_output = 0;

    while (fgets(line, sizeof(line), input_file)) {

        long long joltage = max_joltage(line, NUM_DIGITS);
        solution_output += joltage;

    }

    fclose(input_file);

    printf("The total part 2 joltage is: %lld\n", solution_output);

}


int main() {
    part1();
    part2();

    return 0;
}