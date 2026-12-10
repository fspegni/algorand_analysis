bcg_labels -rename -total add_proba.ren MALGORAND_min_prob.bcg \ 
                                        MALGORAND_min_prob_ren.bcg

bcg_open MALGORAND_min_prob_ren.bcg evaluator5 prob_commit_prop_block.mcl

bcg_open MALGORAND_min_prob_ren.bcg evaluator5 prob_commit_empty_block.mcl
