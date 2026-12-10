"""Stage 03 — run clustering and thesis analyses on the stage01 dataset."""

if __package__:
    from .cluster_analysis import main, run
else:
    from cluster_analysis import main, run

if __name__ == "__main__":
    main()
