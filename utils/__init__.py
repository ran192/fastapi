from .SPSS_reliability import SPSSReliability
from .SPSS_transformation import SPSSTransformation
from .SPSS_merge_columns import SPSSMergeColumns
from .SPSS_one_sample import SPSSOneSample
from .SPSS_independent import SPSSIndependent
from .SPSS_paired import SPSSPaired

SPSS_FUNCTIONS = {
    "reliability": SPSSReliability,
    "transformation": SPSSTransformation,
    "merge": SPSSMergeColumns,
    "one_sample": SPSSOneSample,
    "independent": SPSSIndependent,
    "paired": SPSSPaired
}
