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

long long check_invalid_id(long long id, int num_chunks) {
    char lower_char[64];
    sprintf(lower_char, "%lld", id);
    int str_length = strlen(lower_char);

    int invalid_id = 0;

    if (str_length % num_chunks == 0) {
        invalid_id = 1;
        int chunk_length = str_length / num_chunks;
        char first_chunk[32];
        strncpy(first_chunk, lower_char, chunk_length);
        first_chunk[chunk_length] = '\0';

        for (int i = 1; i < num_chunks; i++) {
            char chunk[32];
            strncpy(chunk, lower_char + (i * chunk_length), chunk_length);
            chunk[chunk_length] = '\0';

            if (strcmp(first_chunk, chunk) != 0) {
                invalid_id = 0;
                break;
            }

        }
    }
    if (invalid_id == 1) {
        return id;
    } else {
        return 0;
    }
}

void part1() {
    FILE *file = openFile("puzzle_input/input2.txt");
    char line[1024];
    long long sum_invalid_ids = 0;

    while (fgets(line, sizeof(line), file)) {
        // printf("%s\n", line);
        char *id_range = strtok(line, ",");

        while (id_range != NULL) {
            char *dash = strchr(id_range, '-');
            *dash = '\0';
            char *left = id_range;
            char *right = dash + 1;

            long long lower_id = atoll(left);
            long long upper_id = atoll(right);

            // printf("Checking range %lld-%lld\n", lower_id, upper_id);

            for (;lower_id <= upper_id; lower_id++) {
                sum_invalid_ids += check_invalid_id(lower_id, 2);
            }

            id_range = strtok(NULL, ",");
        }
    }

    fclose(file);

    printf("Part 1 - Sum of invalid ids: %lld\n", sum_invalid_ids);
}

void part2() {
    FILE *file = openFile("puzzle_input/input2.txt");
    char line[1024];
    long long sum_invalid_ids = 0;

    while (fgets(line, sizeof(line), file)) {
        // printf("%s\n", line);
        char *id_range = strtok(line, ",");

        while (id_range != NULL) {
            char *dash = strchr(id_range, '-');
            *dash = '\0';
            char *left = id_range;
            char *right = dash + 1;

            long long lower_id = atoll(left);
            long long upper_id = atoll(right);

            // printf("Checking range %lld-%lld\n", lower_id, upper_id);

            for (;lower_id <= upper_id; lower_id++) {
                int max_str_len = strlen(right);
                for (int i=2; i <= max_str_len; i++) {
                    if (check_invalid_id(lower_id, i) > 0) {
                        // printf("%lld is invalid.\n", lower_id);
                        sum_invalid_ids += lower_id;
                        break;
                    }
                }
            }

            id_range = strtok(NULL, ",");
        }
    }

    fclose(file);

    printf("Part 2 - Sum of invalid ids: %lld\n", sum_invalid_ids);
}

int main() {
    part1();
    part2();
    return 0;
}
