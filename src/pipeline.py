
from . import extract
from . import skills
from . import transform
from . import load
from . import export


def main():

    print("========== JOB MARKET TRACKER PIPELINE STARTED ==========")

    print("\nSTEP 1: EXTRACTING JOBS")
    extract.main()

    print("\nSTEP 2: CLEANING JOB DATA")
    transform.main()

    print("\nSTEP 3: EXTRACTING JOB SKILLS")
    skills.main()

    print("\nSTEP 4: LOADING DATA INTO DATABASE")
    load.main()

    print("\nSTEP 5: EXPORTING DATA FOR DASHBOARD")
    export.main()

    print("========== JOB MARKET TRACKER PIPELINE COMPLETED ==========")


if __name__ == "__main__":
    main()
