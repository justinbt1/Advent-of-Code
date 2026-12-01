from collections import Counter


def get_container_ids(container_ids, invert=False):
    container_count = Counter(container_ids)

    highest_ids = []
    for _ in range(3):
        highest = None
        container_id_with_highest_count = None

        for container_id, count in container_count.items():
            count = count * -1 if invert else count
            if highest is None or count > highest:
                highest = count
                container_id_with_highest_count = container_id
    
        highest_ids.append(container_id_with_highest_count)
        del container_count[container_id_with_highest_count]

    product = 1
    for i in highest_ids:
        product *= i
        
    return product


def find_containers():
    with open('2026/data/1.txt', 'rt') as container_ids:
        container_ids = [int(i) for i in container_ids.read().splitlines()]

    part_one = get_container_ids(container_ids)
    print(part_one)

    part_two = get_container_ids(container_ids, invert=True)
    print(part_two)


if __name__ == '__main__':
    find_containers()
