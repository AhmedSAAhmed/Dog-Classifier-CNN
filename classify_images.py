def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels for images and adds them to results dictionary.
    Adds to results_dic each item:
      index 1 = classifier label (string)
      index 2 = 1/0 match (int)
    """
    from classifier import classifier

    for filename in results_dic:
        # Build full path to image file
        image_path = images_dir + filename

        # Get classifier label, normalize
        classifier_label = classifier(image_path, model).lower().strip()

        # Get pet label
        pet_label = results_dic[filename][0].lower().strip()

        # Determine match (pet label must be within classifier label string)
        match = 1 if pet_label in classifier_label else 0

        # Add classifier label and match to results_dic
        results_dic[filename].extend([classifier_label, match])
