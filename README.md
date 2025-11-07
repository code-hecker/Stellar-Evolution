--------------------------------------------------------------------------------------------------------------------------------
Required Applications:
Visual Studio Code
	-Python
	-Jupyter Notebook

Latest numpy and pip versions are okay (doesn't really matter)
But make sure you have IPython kernel for cell-wise execution in notebook


Required libraries:

-numpy
-mesaPlot
-flask
-flask_cors

--------------------------------------------------------------------------------------------------------------------------------
Required Data:

Extract the 'single_11Msun.tar' file as follows:

tar xvzf single_11Msun.tar.gz
cd single_11Msun
tar xvzf LOGS.tar.gz

*Extract it in the same folder

If we want to do this for different stars:
https://zenodo.org/records/5032250
--------------------------------------------------------------------------------------------------------------------------------
References:

For effective temperature to rgb to perceived colour (CIE)
https://colour.readthedocs.io/en/v0.3.9/colour.models.rgb.dataset.cie_rgb.html#cie-rgb-colourspace

For building the building the backend (source code of astro-tulips ~ Eva Laplace)
https://ui.adsabs.harvard.edu/abs/2022A%26C....3800516L/abstract

For the data file handling
https://pypi.org/project/mesaPlot/

Honorary Mentions:
Gemini, Siddharth Sastri
------------------------------------------------------------x--------------------------------------------------------------------