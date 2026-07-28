"""
===============================================================================
HAZARD DATA CONSOLIDATION, NORMALIZATION, AND QUINTILE SCORING PIPELINE
===============================================================================

OVERVIEW
--------
This script automates the batch processing of multi-hazard spatial data (shapefiles).
It detects hazard directories, reads individual shapefiles, standardizes column 
types, aligns coordinate reference systems (CRS), merges records into a unified 
dataset, and performs statistical transformations (Min-Max Normalization and 
Quintile Scoring).

INPUT COLUMNS USED
------------------
1. 'Total'      : Numeric column representing the raw extent or magnitude of 
                  hazard exposure.
2. 'PercentExp' : Percentage of exposure (converted from text to numeric and 
                  rounded to 3 decimal places).
3. 'geometry'   : Spatial geometric features (polygons, lines, points) read from 
                  input shapefiles.

COLUMNS CREATED / PROCESSED
---------------------------
1. 'Hazard'     : [String] Name of the hazard category, extracted from folder name.
2. 'FileName'   : [String] Source shapefile filename (e.g., 'flood_zone.shp').
3. 'NormExtent' : [Float] Min-Max normalized extent value rescaled between 0.0 and 1.0.
4. 'ExtScore'   : [Integer] Quintile score (1–5) based on normalized hazard extent.
5. 'PerScore'   : [Integer] Quintile score (1–5) based on percentage exposure.

CALCULATIONS PERFORMED & MATHEMATICAL FORMULAS
----------------------------------------------
1. Min-Max Normalization ('NormExtent'):
   Rescales the raw 'Total' value across the entire consolidated dataset to a [0, 1] range.
   
   Formula:
       NormExtent = (Total - Total_min) / (Total_max - Total_min)
   
   * Exception Handling: If Total_max == Total_min (i.e., uniform values or single record),
     NormExtent is assigned 0.0 to avoid division-by-zero errors.

2. Quintile Classification ('ExtScore' & 'PerScore'):
   Ranks records and splits them into 5 equal-sized statistical groups (20% quantiles):
       - Score 1: 0th  to 20th percentile  (Very Low)
       - Score 2: 20th to 40th percentile  (Low)
       - Score 3: 40th to 60th percentile  (Moderate)
       - Score 4: 60th to 80th percentile  (High)
       - Score 5: 80th to 100th percentile (Very High)

   * Tie-Breaking Protocol: `.rank(method='first')` is applied prior to `pd.qcut()`. 
     This resolves duplicate values (e.g., multiple zeros) by enforcing unique order,
     preventing bin boundary collision errors in pandas.
===============================================================================
"""