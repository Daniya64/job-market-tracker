
import extract
import transform
import skills
import load


def main():

    print("\n========== JOBPULSE PIPELINE STARTED ==========")

    print("\nSTEP 1: EXTRACTING JOBS")
    extract.main()

    print("\nSTEP 2: CLEANING JOB DATA")
    transform.main()

    print("\nSTEP 3: EXTRACTING JOB SKILLS")
    skills.main()

    print("\nSTEP 4: LOADING DATA INTO DATABASE")
    load.main()

    print("\n========== JOBPULSE PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    main()
