from sort.bubble_sort import bubble_sort


def test_ordena_vetor_desordenado():
    v = [5, 2, 8, 1, 3]

    bubble_sort(v)

    assert v == [1, 2, 3, 5, 8]


def test_ordena_vetor_ja_ordenado():
    v = [1, 2, 3, 4, 5]

    bubble_sort(v)

    assert v == [1, 2, 3, 4, 5]


def test_ordena_vetor_invertido():
    v = [5, 4, 3, 2, 1]

    bubble_sort(v)

    assert v == [1, 2, 3, 4, 5]


def test_ordena_vetor_com_elementos_iguais():
    v = [4, 2, 2, 1, 4]

    bubble_sort(v)

    assert v == [1, 2, 2, 4, 4]


def test_ordena_vetor_vazio():
    v = []

    bubble_sort(v)

    assert v == []


def test_ordena_vetor_com_um_elemento():
    v = [42]

    bubble_sort(v)

    assert v == [42]