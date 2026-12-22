from select_strs import select_strs


def run(matrix, tmp_path):
    output = tmp_path / "result.txt"
    select_strs(matrix, output)
    return output.read_text(encoding="utf8").splitlines()


def test_example_matrix(tmp_path):
    matrix = [
        ["Avion", "sol", "ESTRELLA", "Iman"],
        ["python", "Orden", "Util", "Otonel"],
        ["Esfin", "Abuel", "Ok", "Imagen"],
    ]
    assert run(matrix, tmp_path) == [
        "Avion;0;0", "Orden;1;1", "Otonel;1;3", "Esfin;2;0", "Abuel;2;1", "Imagen;2;3",
    ]


def test_length_limits(tmp_path):
    # 4, 5, 7 and 8 characters
    assert run([["Aaan", "Aaaan", "Aaaaaan", "Aaaaaaan"]], tmp_path) == ["Aaaan;0;1", "Aaaaaan;0;2"]


def test_rejects_other_patterns(tmp_path):
    # accent, lowercase start, consonant start, wrong last letter, uppercase inside
    assert run([["Ávion", "avion", "Bacon", "Avios", "AvIon"]], tmp_path) == []


def test_empty_matrix(tmp_path):
    assert run([], tmp_path) == []
