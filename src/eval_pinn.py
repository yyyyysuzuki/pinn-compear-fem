import numpy as np
import toolbox as tb

PTH_GROUNDTRUTHVTK = '../data/groundtruth_gen44ind61.vtk'
PTH_PREDICTIONVTK  = '../data/pinnprediction_gen44ind61.vtk'
PTH_ABSERROR       = '../results/abserror_gen44ind61.vtk'
PTH_PREDICTIONAFTERSCALING = '../results/pinnpredictionscaling_gen44ind61.vtk'

SCALING_FACTOR = 1e+6

nodes_xy, elements, point_scalar, cell_vec2      = tb.read_vtk(PTH_GROUNDTRUTHVTK)
nodes_xy, elements, point_scalar_pred, cell_vec2 = tb.read_vtk(PTH_PREDICTIONVTK)
abs_error = np.abs(point_scalar - point_scalar_pred/SCALING_FACTOR)
tb.Paraview_Bvector_Acontour(PTH_ABSERROR, abs_error, cell_vec2[:,0], cell_vec2[:,1], nodes_xy, elements)
tb.Paraview_Bvector_Acontour(PTH_PREDICTIONAFTERSCALING, point_scalar_pred/SCALING_FACTOR, cell_vec2[:,0], cell_vec2[:,1], nodes_xy, elements)