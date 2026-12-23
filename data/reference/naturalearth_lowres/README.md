# Natural Earth low-resolution country boundaries

These five shapefile components are byte-for-byte copies of `naturalearth_lowres` shipped by [GeoPandas v0.14.4](https://github.com/geopandas/geopandas/tree/v0.14.4/geopandas/datasets/naturalearth_lowres). The Natural Earth dataset is in the public domain ([terms of use](https://www.naturalearthdata.com/about/terms-of-use/)). Made with Natural Earth.

The original geographic figure used `geopandas.datasets.get_path('naturalearth_lowres')`. GeoPandas 1.x no longer ships that dataset, so we retain the same map source locally to preserve geographic figure reproducibility, including its original country codes and geometry. No study data or region-level counts have been changed. Keep all five components together.
