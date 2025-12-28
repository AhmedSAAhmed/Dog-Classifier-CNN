from os import listdir

def get_pet_labels(image_dir):
    in_files = listdir(image_dir)
    results_dic = dict()

    for idx in range(0, len(in_files), 1):
        if in_files[idx][0] != ".":
            pet_label = ""

            filename = in_files[idx].lower()
            filename = filename.split(".")[0]
            parts = filename.split("_")
            pet_label = " ".join([p for p in parts if p.isalpha()]).strip()

            if in_files[idx] not in results_dic:
                results_dic[in_files[idx]] = [pet_label]
            else:
                print("** Warning: Duplicate files exist in directory:", in_files[idx])

    return results_dic