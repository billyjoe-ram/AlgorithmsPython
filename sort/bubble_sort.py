def bubble_sort(v):
    s_vetor = len(v)

    for i in range(s_vetor - 1):
        swapped = False

        for j in range(s_vetor - 1 - i):
            if v[j] > v[j+1]:
                swap_aux = v[j]
                v[j] = v[j + 1]
                v[j + 1] = swap_aux

                swapped = True

        if not swapped:
            break