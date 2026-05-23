This python script will quickly edit a run_data.star file from a Relion 5 3D auto-body refine job so that the STAR file can be parsed by ArtiaX. Currently, ArtiaX seems to have an issue with some of the columns produced by Refine3D, so this just strips the star file down to the necessary columns. 

To run, just `python3 make_artiax_star.py run_data.star` and that's it. It will make a new star file called artiax_run_data.star which you can load into ArtiaX as normal.
Happy processing!
