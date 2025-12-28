#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/check_images.py
#
# PROGRAMMER: Ahmed Salama
# DATE CREATED: 27/12/2025
# REVISED DATE:
# PURPOSE: Classifies pet images using a pretrained CNN model, compares these
#          classifications to the true identity of the pets in the images, and
#          summarizes how well the CNN performed.

from time import time

# Imports print functions that check the lab
from print_functions_for_lab_checks import *

# Imports functions created for this program
from get_input_args import get_input_args
from get_pet_labels import get_pet_labels
from classify_images import classify_images
from adjust_results4_isadog import adjust_results4_isadog
from calculates_results_stats import calculates_results_stats
from print_results import print_results


def main():
    # Measure total program runtime by collecting start time
    start_time = time()

    # Retrieve command line arguments
    in_arg = get_input_args()

    # Check command line arguments
    check_command_line_arguments(in_arg)

    # Create results dictionary with pet labels from filenames
    results = get_pet_labels(in_arg.dir)

    # Check results dictionary for pet labels
    check_creating_pet_image_labels(results)

    # Add classifier labels and match results to results dictionary
    classify_images(in_arg.dir, results, in_arg.arch)

    # Check results dictionary after classification
    check_classifying_images(results)

    # Adjust results dictionary for is-a-dog flags using dogfile
    adjust_results4_isadog(results, in_arg.dogfile)

    # Check results dictionary after is-a-dog adjustment
    check_classifying_labels_as_dogs(results)

    # Calculate statistics
    results_stats = calculates_results_stats(results)

    # Check results stats
    check_calculating_results(results, results_stats)

    # Print results
    print_results(results, results_stats, in_arg.arch, True, True)

    # Measure runtime
    end_time = time()
    tot_time = end_time - start_time

    print("\n** Total Elapsed Runtime:",
          str(int(tot_time // 3600)) + ":" +
          str(int((tot_time % 3600) // 60)) + ":" +
          str(int(tot_time % 60)))


if __name__ == "__main__":
    main()
