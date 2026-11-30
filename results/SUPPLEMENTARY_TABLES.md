# Supplementary Tables

Results that the paper summarizes or refers to the repository for, copied from the saved outputs of `notebooks/notebook.ipynb` (run with the same five seeds, 13, 1, 2, 3, 4, and the same spatial folds as the paper). Each section names the notebook section it comes from and the reviewer comments it answers. Regenerate by rerunning the notebook.

Tuning grids and their validation results are in `laboratory/` (`baseline_tuning.py`, `sage_tuning.py`, `gnn_ablation.py`, and the CSV files in `laboratory/results/`).

## Main results (mean over five seeds, fold SD, seed SD)

Notebook section: *Main results: all models, same folds, primary buffer*. Answers: Table 3 of the paper, with spreads.

```
Label buffer: 100 m | seeds [13, 1, 2, 3, 4] | mean positive rate across folds (random-scorer AUC-PR): 0.062
mean over seeds and folds ± std over folds (seed-averaged); seed sd = std over seeds of the fold-averaged score
```

```
                                                   AUC-PR  \
model                                                       
GraphSAGE                   0.571 ± 0.099 (seed sd 0.003)   
GraphSAGE (adjacency only)  0.603 ± 0.123 (seed sd 0.012)   
GCN                         0.597 ± 0.126 (seed sd 0.006)   
GAT                         0.588 ± 0.130 (seed sd 0.004)   
Random forest               0.571 ± 0.128 (seed sd 0.004)   
XGBoost                     0.559 ± 0.117 (seed sd 0.006)   
KDE (historical deaths)     0.153 ± 0.070 (seed sd 0.000)   

                                             Recall@top5%  \
model                                                       
GraphSAGE                   0.515 ± 0.153 (seed sd 0.006)   
GraphSAGE (adjacency only)  0.514 ± 0.130 (seed sd 0.007)   
GCN                         0.531 ± 0.135 (seed sd 0.014)   
GAT                         0.524 ± 0.136 (seed sd 0.007)   
Random forest               0.508 ± 0.099 (seed sd 0.019)   
XGBoost                     0.536 ± 0.106 (seed sd 0.013)   
KDE (historical deaths)     0.129 ± 0.049 (seed sd 0.000)   

                                            Recall@top10%  \
model                                                       
GraphSAGE                   0.760 ± 0.123 (seed sd 0.010)   
GraphSAGE (adjacency only)  0.749 ± 0.150 (seed sd 0.015)   
GCN                         0.761 ± 0.138 (seed sd 0.002)   
GAT                         0.776 ± 0.152 (seed sd 0.007)   
Random forest               0.750 ± 0.129 (seed sd 0.004)   
XGBoost                     0.727 ± 0.156 (seed sd 0.008)   
KDE (historical deaths)     0.287 ± 0.110 (seed sd 0.000)   

                                                    Brier  
model                                                      
GraphSAGE                   0.096 ± 0.038 (seed sd 0.005)  
GraphSAGE (adjacency only)  0.105 ± 0.046 (seed sd 0.007)  
GCN                         0.095 ± 0.035 (seed sd 0.001)  
GAT                         0.097 ± 0.045 (seed sd 0.002)  
Random forest               0.069 ± 0.031 (seed sd 0.001)  
XGBoost                     0.070 ± 0.028 (seed sd 0.001)  
KDE (historical deaths)                               n/a
```

```
seed                           1      2      3      4      13
model                                                        
GraphSAGE                   0.573  0.574  0.570  0.566  0.572
GraphSAGE (adjacency only)  0.591  0.622  0.609  0.599  0.597
GCN                         0.600  0.601  0.598  0.586  0.600
GAT                         0.588  0.585  0.589  0.584  0.593
Random forest               0.572  0.575  0.572  0.563  0.572
XGBoost                     0.560  0.561  0.562  0.549  0.562
KDE (historical deaths)     0.153  0.153  0.153  0.153  0.153
```

## AUC-PR per fold (seed-averaged)

Notebook section: *AUC-PR per fold*. Answers: Per-fold results (R4-W1).

```
model  GraphSAGE  GraphSAGE (adjacency only)    GCN    GAT  Random forest  \
fold                                                                        
0          0.705                       0.768  0.791  0.774          0.730   
1          0.562                       0.653  0.564  0.555          0.631   
2          0.515                       0.503  0.526  0.506          0.472   
3          0.625                       0.630  0.640  0.657          0.610   
4          0.449                       0.463  0.464  0.446          0.412   

model  XGBoost  KDE (historical deaths)  
fold                                     
0        0.709                    0.115  
1        0.640                    0.248  
2        0.459                    0.159  
3        0.554                    0.178  
4        0.433                    0.062
```

## Paired per-fold comparisons

Notebook section: *Paired per-fold comparisons*. Answers: R2-C1, R3-C1.

```
                                            mean diff    std  \
GraphSAGE - Random forest                       0.000  0.047   
GraphSAGE - GraphSAGE (adjacency only)         -0.032  0.043   
GraphSAGE (adjacency only) - Random forest      0.033  0.012   
GraphSAGE - GCN                                -0.026  0.034   
GraphSAGE - GAT                                -0.017  0.034   
XGBoost - Random forest                        -0.012  0.030   
Random forest - KDE (historical deaths)         0.418  0.118   
GAT - GCN                                      -0.009  0.016   
GCN - Random forest                             0.026  0.053   
GAT - Random forest                             0.017  0.052   

                                            folds where first model wins  
GraphSAGE - Random forest                                              3  
GraphSAGE - GraphSAGE (adjacency only)                                 1  
GraphSAGE (adjacency only) - Random forest                             5  
GraphSAGE - GCN                                                        0  
GraphSAGE - GAT                                                        3  
XGBoost - Random forest                                                2  
Random forest - KDE (historical deaths)                                5  
GAT - GCN                                                              1  
GCN - Random forest                                                    4  
GAT - Random forest                                                    4
```

## Paired tests and bootstrap confidence intervals

Notebook section: *Uncertainty of the main comparison: paired tests and bootstrap CIs (MJ-01)*. Answers: R2-C1, R3-C1, R4-W1.

```
                                            mean diff  fold sd of diff  \
comparison                                                               
GraphSAGE (adjacency only) - Random forest     0.0325           0.0124   
GCN - Random forest                            0.0260           0.0529   
GAT - Random forest                            0.0168           0.0517   
GraphSAGE - Random forest                      0.0001           0.0469   
GraphSAGE - GraphSAGE (adjacency only)        -0.0324           0.0432   

                                           folds won  paired t-test p  \
comparison                                                              
GraphSAGE (adjacency only) - Random forest    5 of 5           0.0042   
GCN - Random forest                           4 of 5           0.3331   
GAT - Random forest                           4 of 5           0.5085   
GraphSAGE - Random forest                     3 of 5           0.9954   
GraphSAGE - GraphSAGE (adjacency only)        1 of 5           0.1686   

                                            Wilcoxon p  
comparison                                              
GraphSAGE (adjacency only) - Random forest      0.0625  
GCN - Random forest                             0.6250  
GAT - Random forest                             0.6250  
GraphSAGE - Random forest                       1.0000  
GraphSAGE - GraphSAGE (adjacency only)          0.1875
```

```
                                                            diff  95% CI low  \
resample       comparison                                                      
segments       GraphSAGE (adjacency only) - Random forest  0.033      -0.009   
               GCN - Random forest                         0.026      -0.010   
               GAT - Random forest                         0.017      -0.019   
               GraphSAGE - Random forest                   0.000      -0.050   
               GraphSAGE - GraphSAGE (adjacency only)     -0.032      -0.061   
spatial blocks GraphSAGE (adjacency only) - Random forest  0.033      -0.033   
               GCN - Random forest                         0.026      -0.033   
               GAT - Random forest                         0.017      -0.042   
               GraphSAGE - Random forest                   0.000      -0.093   
               GraphSAGE - GraphSAGE (adjacency only)     -0.032      -0.090   

                                                           95% CI high  \
resample       comparison                                                
segments       GraphSAGE (adjacency only) - Random forest        0.068   
               GCN - Random forest                               0.059   
               GAT - Random forest                               0.051   
               GraphSAGE - Random forest                         0.049   
               GraphSAGE - GraphSAGE (adjacency only)            0.005   
spatial blocks GraphSAGE (adjacency only) - Random forest        0.087   
               GCN - Random forest                               0.070   
               GAT - Random forest                               0.068   
               GraphSAGE - Random forest                         0.062   
               GraphSAGE - GraphSAGE (adjacency only)            0.007   

                                                           share of draws > 0  
resample       comparison                                                      
segments       GraphSAGE (adjacency only) - Random forest               0.931  
               GCN - Random forest                                      0.924  
               GAT - Random forest                                      0.815  
               GraphSAGE - Random forest                                0.500  
               GraphSAGE - GraphSAGE (adjacency only)                   0.041  
spatial blocks GraphSAGE (adjacency only) - Random forest               0.804  
               GCN - Random forest                                      0.777  
               GAT - Random forest                                      0.697  
               GraphSAGE - Random forest                                0.405  
               GraphSAGE - GraphSAGE (adjacency only)                   0.056
```

## Seed stability

Notebook section: *Seed stability of every model*. Answers: R1-C6.

```
model  GraphSAGE  GraphSAGE (adjacency only)    GCN    GAT  Random forest  \
mean       0.571                       0.603  0.597  0.588          0.571   
std        0.003                       0.012  0.006  0.004          0.004   
min        0.566                       0.591  0.586  0.584          0.563   
max        0.574                       0.622  0.601  0.593          0.575   

model  XGBoost  KDE (historical deaths)  
mean     0.559                    0.153  
std      0.006                    0.000  
min      0.549                    0.153  
max      0.562                    0.153
```

## Length-budget recall (deaths caught within 5% and 10% of road length; score-per-km ranking; chance level)

Notebook section: *Length-budget recall: deaths caught per kilometre of road flagged (MJ-07)*. Answers: R2-C5, R3-C5, R4-W5.

```
Share of deaths caught (mean ± std over folds, seed-averaged)
```

```
selection                  top 5% of segments top 10% of segments  \
model                                                               
GraphSAGE                       0.791 ± 0.066       0.918 ± 0.053   
GraphSAGE (adjacency only)       0.81 ± 0.081       0.922 ± 0.053   
GCN                             0.809 ± 0.071        0.932 ± 0.06   
GAT                             0.788 ± 0.082       0.936 ± 0.061   
Random forest                   0.751 ± 0.098        0.93 ± 0.049   
XGBoost                         0.827 ± 0.102       0.928 ± 0.048   
KDE (historical deaths)          0.15 ± 0.086       0.326 ± 0.241   

selection                  5% of km, by score 10% of km, by score  \
model                                                               
GraphSAGE                       0.186 ± 0.051       0.373 ± 0.094   
GraphSAGE (adjacency only)      0.208 ± 0.048       0.394 ± 0.082   
GCN                               0.2 ± 0.077        0.33 ± 0.128   
GAT                              0.153 ± 0.08       0.317 ± 0.132   
Random forest                    0.18 ± 0.088       0.336 ± 0.042   
XGBoost                          0.171 ± 0.11          0.27 ± 0.1   
KDE (historical deaths)         0.086 ± 0.096       0.171 ± 0.058   

selection                  5% of km, by score per km  \
model                                                  
GraphSAGE                              0.074 ± 0.041   
GraphSAGE (adjacency only)             0.071 ± 0.041   
GCN                                     0.08 ± 0.038   
GAT                                    0.086 ± 0.048   
Random forest                          0.077 ± 0.036   
XGBoost                                0.074 ± 0.032   
KDE (historical deaths)                          n/a   

selection                  10% of km, by score per km  
model                                                  
GraphSAGE                                0.154 ± 0.06  
GraphSAGE (adjacency only)               0.14 ± 0.056  
GCN                                     0.149 ± 0.057  
GAT                                     0.138 ± 0.055  
Random forest                           0.152 ± 0.041  
XGBoost                                  0.15 ± 0.046  
KDE (historical deaths)                           n/a
```

```
Share of the fold's road km used
```

```
selection                   top 5% of segments  top 10% of segments  \
model                                                                 
GraphSAGE                                0.268                0.383   
GraphSAGE (adjacency only)               0.285                0.382   
GCN                                      0.293                0.405   
GAT                                      0.292                0.403   
Random forest                            0.289                0.420   
XGBoost                                  0.324                0.423   
KDE (historical deaths)                  0.074                0.142   

selection                   5% of km, by score  10% of km, by score  \
model                                                                 
GraphSAGE                                 0.05                  0.1   
GraphSAGE (adjacency only)                0.05                  0.1   
GCN                                       0.05                  0.1   
GAT                                       0.05                  0.1   
Random forest                             0.05                  0.1   
XGBoost                                   0.05                  0.1   
KDE (historical deaths)                   0.05                  0.1   

selection                   5% of km, by score per km  \
model                                                   
GraphSAGE                                        0.05   
GraphSAGE (adjacency only)                       0.05   
GCN                                              0.05   
GAT                                              0.05   
Random forest                                    0.05   
XGBoost                                          0.05   
KDE (historical deaths)                           NaN   

selection                   10% of km, by score per km  
model                                                   
GraphSAGE                                          0.1  
GraphSAGE (adjacency only)                         0.1  
GCN                                                0.1  
GAT                                                0.1  
Random forest                                      0.1  
XGBoost                                            0.1  
KDE (historical deaths)                            NaN
```

```
                                                                       mean diff  \
selection                  comparison                                              
top 10% of segments        GraphSAGE (adjacency only) - Random forest     -0.008   
                           GraphSAGE (adjacency only) - XGBoost           -0.006   
10% of km, by score        GraphSAGE (adjacency only) - Random forest      0.058   
                           GraphSAGE (adjacency only) - XGBoost            0.124   
10% of km, by score per km GraphSAGE (adjacency only) - Random forest     -0.013   
                           GraphSAGE (adjacency only) - XGBoost           -0.011   

                                                                      folds where GraphSAGE wins  \
selection                  comparison                                                              
top 10% of segments        GraphSAGE (adjacency only) - Random forest                     1 of 5   
                           GraphSAGE (adjacency only) - XGBoost                           1 of 5   
10% of km, by score        GraphSAGE (adjacency only) - Random forest                     4 of 5   
                           GraphSAGE (adjacency only) - XGBoost                           4 of 5   
10% of km, by score per km GraphSAGE (adjacency only) - Random forest                     1 of 5   
                           GraphSAGE (adjacency only) - XGBoost                           1 of 5   

                                                                                                      per fold  
selection                  comparison                                                                           
top 10% of segments        GraphSAGE (adjacency only) - Random forest         [-0.02, 0.0, 0.002, -0.023, 0.0]  
                           GraphSAGE (adjacency only) - XGBoost               [-0.02, 0.0, 0.024, -0.033, 0.0]  
10% of km, by score        GraphSAGE (adjacency only) - Random forest     [-0.009, 0.168, 0.048, 0.069, 0.015]  
                           GraphSAGE (adjacency only) - XGBoost            [-0.006, 0.15, 0.011, 0.249, 0.215]  
10% of km, by score per km GraphSAGE (adjacency only) - Random forest  [-0.012, -0.012, -0.031, 0.052, -0.062]  
                           GraphSAGE (adjacency only) - XGBoost        [-0.021, -0.018, -0.009, 0.016, -0.023]
```

```
Random scorer: 100 draws per fold; share of km used by the top segments: top 5% of segments 0.051, top 10% of segments 0.100
```

```
selection                  top 5% of segments top 10% of segments  \
model                                                               
GraphSAGE (adjacency only)       0.81 ± 0.081       0.922 ± 0.053   
Random forest                   0.751 ± 0.098        0.93 ± 0.049   
XGBoost                         0.827 ± 0.102       0.928 ± 0.048   
Random (chance level)           0.070 ± 0.022       0.134 ± 0.036   

selection                  5% of km, by score 10% of km, by score  
model                                                              
GraphSAGE (adjacency only)      0.208 ± 0.048       0.394 ± 0.082  
Random forest                    0.18 ± 0.088       0.336 ± 0.042  
XGBoost                          0.171 ± 0.11          0.27 ± 0.1  
Random (chance level)           0.061 ± 0.017       0.126 ± 0.032
```

## Random forest and XGBoost with neighbor-averaged features

Notebook section: *Neighbor-averaged features for the tree baselines (MJ-03)*. Answers: R2-C3, R4-W3.

```
Mean over seeds and folds ± fold SD
```

```
                                           AUC-PR  Recall@top10%  \
model                                                              
GraphSAGE (adjacency only)          0.603 ± 0.123   0.749 ± 0.15   
Random forest                       0.571 ± 0.128   0.75 ± 0.129   
XGBoost                             0.559 ± 0.117  0.727 ± 0.156   
Random forest + 1-hop mean            0.58 ± 0.14  0.757 ± 0.125   
Random forest + 1- and 2-hop means    0.58 ± 0.13  0.748 ± 0.138   
XGBoost + 1-hop mean                 0.57 ± 0.146  0.756 ± 0.139   
XGBoost + 1- and 2-hop means        0.568 ± 0.126  0.744 ± 0.153   

                                    Deaths@10% km  
model                                              
GraphSAGE (adjacency only)          0.394 ± 0.082  
Random forest                       0.336 ± 0.042  
XGBoost                                0.27 ± 0.1  
Random forest + 1-hop mean          0.369 ± 0.155  
Random forest + 1- and 2-hop means  0.401 ± 0.107  
XGBoost + 1-hop mean                0.355 ± 0.148  
XGBoost + 1- and 2-hop means        0.366 ± 0.122
```

```
                                                  mean diff  \
metric        GraphSAGE (adj.) minus                          
AUC-PR        Random forest + 1-hop mean              0.023   
              Random forest + 1- and 2-hop means      0.023   
              XGBoost + 1-hop mean                    0.033   
              XGBoost + 1- and 2-hop means            0.035   
              Random forest                           0.033   
              XGBoost                                 0.045   
Deaths@10% km Random forest + 1-hop mean              0.026   
              Random forest + 1- and 2-hop means     -0.007   
              XGBoost + 1-hop mean                    0.039   
              XGBoost + 1- and 2-hop means            0.028   
              Random forest                           0.058   
              XGBoost                                 0.124   

                                                 folds GraphSAGE wins  \
metric        GraphSAGE (adj.) minus                                    
AUC-PR        Random forest + 1-hop mean                       4 of 5   
              Random forest + 1- and 2-hop means               4 of 5   
              XGBoost + 1-hop mean                             4 of 5   
              XGBoost + 1- and 2-hop means                     4 of 5   
              Random forest                                    5 of 5   
              XGBoost                                          5 of 5   
Deaths@10% km Random forest + 1-hop mean                       3 of 5   
              Random forest + 1- and 2-hop means               2 of 5   
              XGBoost + 1-hop mean                             2 of 5   
              XGBoost + 1- and 2-hop means                     3 of 5   
              Random forest                                    4 of 5   
              XGBoost                                          4 of 5   

                                                  paired t-test p  
metric        GraphSAGE (adj.) minus                               
AUC-PR        Random forest + 1-hop mean                   0.1951  
              Random forest + 1- and 2-hop means           0.1263  
              XGBoost + 1-hop mean                         0.1411  
              XGBoost + 1- and 2-hop means                 0.0391  
              Random forest                                0.0042  
              XGBoost                                      0.0155  
Deaths@10% km Random forest + 1-hop mean                   0.5351  
              Random forest + 1- and 2-hop means           0.8137  
              XGBoost + 1-hop mean                         0.4668  
              XGBoost + 1- and 2-hop means                 0.4168  
              Random forest                                0.1286  
              XGBoost                                      0.0764
```

## GCN and GAT on adjacency edges only

Notebook section: *GCN and GAT on physical adjacency only (MJ-04)*. Answers: R1-C2, R2-C3.

```
Mean over seeds and folds ± fold SD
```

```
                                           AUC-PR  Recall@top10%  \
model                                                              
GraphSAGE (adjacency only)          0.603 ± 0.123   0.749 ± 0.15   
GCN                                 0.597 ± 0.126  0.761 ± 0.138   
GCN (adjacency only)                0.601 ± 0.123   0.77 ± 0.129   
GAT                                  0.588 ± 0.13  0.776 ± 0.152   
GAT (adjacency only)                  0.59 ± 0.13  0.772 ± 0.149   
Random forest                       0.571 ± 0.128   0.75 ± 0.129   
Random forest + 1- and 2-hop means    0.58 ± 0.13  0.748 ± 0.138   

                                    Deaths@10% km  
model                                              
GraphSAGE (adjacency only)          0.394 ± 0.082  
GCN                                  0.33 ± 0.128  
GCN (adjacency only)                0.341 ± 0.114  
GAT                                 0.317 ± 0.132  
GAT (adjacency only)                 0.31 ± 0.129  
Random forest                       0.336 ± 0.042  
Random forest + 1- and 2-hop means  0.401 ± 0.107
```

```
                                                                  mean diff  \
metric        comparison                                                      
AUC-PR        GCN (adjacency only) - GCN                              0.005   
              GAT (adjacency only) - GAT                              0.003   
              GCN (adjacency only) - Random forest                    0.031   
              GAT (adjacency only) - Random forest                    0.019   
              GCN (adjacency only) - Random forest + 1- and 2...      0.021   
              GraphSAGE (adjacency only) - GCN (adjacency only)       0.002   
Deaths@10% km GCN (adjacency only) - GCN                              0.012   
              GAT (adjacency only) - GAT                             -0.007   
              GCN (adjacency only) - Random forest                    0.005   
              GAT (adjacency only) - Random forest                   -0.026   
              GCN (adjacency only) - Random forest + 1- and 2...     -0.060   
              GraphSAGE (adjacency only) - GCN (adjacency only)       0.053   

                                                                 folds first wins  \
metric        comparison                                                            
AUC-PR        GCN (adjacency only) - GCN                                   5 of 5   
              GAT (adjacency only) - GAT                                   4 of 5   
              GCN (adjacency only) - Random forest                         4 of 5   
              GAT (adjacency only) - Random forest                         4 of 5   
              GCN (adjacency only) - Random forest + 1- and 2...           4 of 5   
              GraphSAGE (adjacency only) - GCN (adjacency only)            1 of 5   
Deaths@10% km GCN (adjacency only) - GCN                                   3 of 5   
              GAT (adjacency only) - GAT                                   2 of 5   
              GCN (adjacency only) - Random forest                         3 of 5   
              GAT (adjacency only) - Random forest                         3 of 5   
              GCN (adjacency only) - Random forest + 1- and 2...           3 of 5   
              GraphSAGE (adjacency only) - GCN (adjacency only)            2 of 5   

                                                                  paired t-test p  
metric        comparison                                                           
AUC-PR        GCN (adjacency only) - GCN                                   0.0145  
              GAT (adjacency only) - GAT                                   0.1060  
              GCN (adjacency only) - Random forest                         0.2620  
              GAT (adjacency only) - Random forest                         0.4410  
              GCN (adjacency only) - Random forest + 1- and 2...           0.5256  
              GraphSAGE (adjacency only) - GCN (adjacency only)            0.9280  
Deaths@10% km GCN (adjacency only) - GCN                                   0.6925  
              GAT (adjacency only) - GAT                                   0.4395  
              GCN (adjacency only) - Random forest                         0.9309  
              GAT (adjacency only) - Random forest                         0.6720  
              GCN (adjacency only) - Random forest + 1- and 2...           0.5612  
              GraphSAGE (adjacency only) - GCN (adjacency only)            0.5420
```

## Existing panther crossings vs the risk ranking

Notebook section: *Existing panther crossings vs the risk ranking (MJ-16)*. Answers: R4-W7.

```
61 existing panther crossings; 61 within 200 m of a segment (snap distance median 10 m, max 17 m), on 18 distinct segments; 79% of them on a positive segment
```

```
                            top 5% of segments  top 10% of segments  5% of km  \
GraphSAGE                                0.590                0.967     0.066   
GraphSAGE (adjacency only)               0.770                0.967     0.131   
GCN                                      0.967                0.967     0.082   
GAT                                      0.967                0.967     0.131   
Random forest                            0.934                0.967     0.049   
XGBoost                                  0.934                1.000     0.016   
KDE (historical deaths)                  0.049                0.164     0.033   
Random (mean of 500 draws)               0.055                0.106     0.036   
Random (95th percentile)                 0.213                0.295     0.180   

                            10% of km  
GraphSAGE                       0.213  
GraphSAGE (adjacency only)      0.475  
GCN                             0.672  
GAT                             0.672  
Random forest                   0.279  
XGBoost                         0.148  
KDE (historical deaths)         0.049  
Random (mean of 500 draws)      0.089  
Random (95th percentile)        0.262
```

```
18 segments carry the 61 crossings; crossings per segment: max 11, median 2; median length of these segments 14.5 km
Share of the 18 crossing segments that each model flags
```

```
                            top 5% of segments  top 10% of segments  5% of km  \
GraphSAGE                                0.722                0.944     0.167   
GraphSAGE (adjacency only)               0.833                0.944     0.222   
GCN                                      0.944                0.944     0.222   
GAT                                      0.944                0.944     0.222   
Random forest                            0.833                0.944     0.111   
XGBoost                                  0.833                1.000     0.056   
KDE (historical deaths)                  0.167                0.333     0.111   
Random (mean of 500 draws)               0.051                0.101     0.036   
Random (95th percentile)                 0.167                0.222     0.111   

                            10% of km  
GraphSAGE                       0.389  
GraphSAGE (adjacency only)      0.500  
GCN                             0.500  
GAT                             0.500  
Random forest                   0.278  
XGBoost                         0.222  
KDE (historical deaths)         0.167  
Random (mean of 500 draws)      0.087  
Random (95th percentile)        0.222
```

## Brier score of each model vs a constant prediction (why Brier was dropped)

Notebook section: *Brier score of a constant prediction (MJ-10)*. Answers: R2-C6, R4-M3.

```
                                mean    std  \
constant = test-fold rate      0.058  0.018   
constant = training-fold rate  0.058  0.018   
Random forest                  0.069  0.031   
XGBoost                        0.070  0.028   
GCN                            0.095  0.035   
GraphSAGE                      0.096  0.038   
GAT                            0.097  0.045   
GraphSAGE (adjacency only)     0.105  0.046   

                              folds worse than constant (training rate)  
constant = test-fold rate                                        0 of 5  
constant = training-fold rate                                    0 of 5  
Random forest                                                    3 of 5  
XGBoost                                                          4 of 5  
GCN                                                              5 of 5  
GraphSAGE                                                        5 of 5  
GAT                                                              5 of 5  
GraphSAGE (adjacency only)                                       5 of 5
```

## Label-buffer sensitivity (100, 250, 500 m)

Notebook section: *Label-buffer sensitivity*. Answers: R4-W2.

```
model       GraphSAGE  GraphSAGE (adjacency only)    GCN    GAT  \
Buffer (m)                                                        
100             0.571                       0.603  0.597  0.588   
250             0.550                       0.572  0.555  0.551   
500             0.537                       0.559  0.555  0.549   

model       Random forest  XGBoost  KDE (historical deaths)  positive rate  
Buffer (m)                                                                  
100                 0.571    0.559                    0.153          0.062  
250                 0.560    0.540                    0.185          0.074  
500                 0.561    0.526                    0.193          0.083
```

```
Label buffer: 250 m | positive segments 194 | seeds [13, 1, 2, 3, 4] | mean positive rate across folds (random-scorer AUC-PR): 0.074
Label buffer: 500 m | positive segments 218 | seeds [13, 1, 2, 3, 4] | mean positive rate across folds (random-scorer AUC-PR): 0.083
```

```
                                                   AUC-PR  \
model                                                       
GraphSAGE                   0.550 ± 0.147 (seed sd 0.013)   
GraphSAGE (adjacency only)  0.572 ± 0.144 (seed sd 0.007)   
GCN                         0.555 ± 0.134 (seed sd 0.004)   
GAT                         0.551 ± 0.144 (seed sd 0.005)   
Random forest               0.560 ± 0.144 (seed sd 0.004)   
XGBoost                     0.540 ± 0.129 (seed sd 0.007)   
KDE (historical deaths)     0.185 ± 0.094 (seed sd 0.000)   

                                             Recall@top5%  \
model                                                       
GraphSAGE                   0.421 ± 0.113 (seed sd 0.007)   
GraphSAGE (adjacency only)  0.423 ± 0.091 (seed sd 0.007)   
GCN                         0.444 ± 0.099 (seed sd 0.017)   
GAT                         0.432 ± 0.102 (seed sd 0.014)   
Random forest               0.426 ± 0.088 (seed sd 0.018)   
XGBoost                     0.459 ± 0.107 (seed sd 0.003)   
KDE (historical deaths)     0.123 ± 0.057 (seed sd 0.000)   

                                            Recall@top10%  \
model                                                       
GraphSAGE                   0.686 ± 0.147 (seed sd 0.008)   
GraphSAGE (adjacency only)  0.658 ± 0.136 (seed sd 0.010)   
GCN                         0.694 ± 0.146 (seed sd 0.011)   
GAT                         0.697 ± 0.154 (seed sd 0.008)   
Random forest               0.682 ± 0.117 (seed sd 0.004)   
XGBoost                     0.646 ± 0.114 (seed sd 0.010)   
KDE (historical deaths)     0.286 ± 0.132 (seed sd 0.000)   

                                                    Brier  
model                                                      
GraphSAGE                   0.106 ± 0.043 (seed sd 0.007)  
GraphSAGE (adjacency only)  0.114 ± 0.050 (seed sd 0.008)  
GCN                         0.101 ± 0.035 (seed sd 0.001)  
GAT                         0.114 ± 0.054 (seed sd 0.003)  
Random forest               0.077 ± 0.031 (seed sd 0.000)  
XGBoost                     0.078 ± 0.029 (seed sd 0.001)  
KDE (historical deaths)                               n/a
```

```
                                                   AUC-PR  \
model                                                       
GraphSAGE                   0.537 ± 0.135 (seed sd 0.009)   
GraphSAGE (adjacency only)  0.559 ± 0.141 (seed sd 0.009)   
GCN                         0.555 ± 0.139 (seed sd 0.007)   
GAT                         0.549 ± 0.148 (seed sd 0.007)   
Random forest               0.561 ± 0.149 (seed sd 0.004)   
XGBoost                     0.526 ± 0.123 (seed sd 0.006)   
KDE (historical deaths)     0.193 ± 0.100 (seed sd 0.000)   

                                             Recall@top5%  \
model                                                       
GraphSAGE                   0.373 ± 0.090 (seed sd 0.017)   
GraphSAGE (adjacency only)  0.385 ± 0.079 (seed sd 0.008)   
GCN                         0.389 ± 0.070 (seed sd 0.010)   
GAT                         0.391 ± 0.083 (seed sd 0.010)   
Random forest               0.397 ± 0.105 (seed sd 0.009)   
XGBoost                     0.411 ± 0.078 (seed sd 0.018)   
KDE (historical deaths)     0.111 ± 0.056 (seed sd 0.000)   

                                            Recall@top10%  \
model                                                       
GraphSAGE                   0.639 ± 0.141 (seed sd 0.009)   
GraphSAGE (adjacency only)  0.622 ± 0.133 (seed sd 0.018)   
GCN                         0.655 ± 0.115 (seed sd 0.004)   
GAT                         0.653 ± 0.157 (seed sd 0.003)   
Random forest               0.608 ± 0.086 (seed sd 0.008)   
XGBoost                     0.595 ± 0.089 (seed sd 0.011)   
KDE (historical deaths)     0.252 ± 0.114 (seed sd 0.000)   

                                                    Brier  
model                                                      
GraphSAGE                   0.116 ± 0.053 (seed sd 0.007)  
GraphSAGE (adjacency only)  0.123 ± 0.060 (seed sd 0.007)  
GCN                         0.115 ± 0.046 (seed sd 0.001)  
GAT                         0.128 ± 0.067 (seed sd 0.002)  
Random forest               0.086 ± 0.031 (seed sd 0.001)  
XGBoost                     0.090 ± 0.025 (seed sd 0.001)  
KDE (historical deaths)                               n/a
```

## GraphSAGE hyperparameter sensitivity

Notebook section: *GraphSAGE: hidden units, epochs, dropout, learning rate*. Answers: R1-C4, R2-C6.

```
                  default      GraphSAGE GraphSAGE (adjacency only)
parameter value                                                    
hidden    8.000            0.554 ± 0.118              0.574 ± 0.128
          16.000      yes  0.572 ± 0.111              0.597 ± 0.122
          32.000           0.533 ± 0.070              0.597 ± 0.125
epochs    200.000          0.566 ± 0.106              0.601 ± 0.123
          400.000     yes  0.572 ± 0.111              0.597 ± 0.122
          800.000          0.558 ± 0.084              0.591 ± 0.113
dropout   0.300            0.555 ± 0.060              0.600 ± 0.112
          0.500       yes  0.572 ± 0.111              0.597 ± 0.122
          0.700            0.533 ± 0.127              0.540 ± 0.127
lr        0.005            0.571 ± 0.098              0.593 ± 0.123
          0.010       yes  0.572 ± 0.111              0.597 ± 0.122
          0.020            0.557 ± 0.094              0.597 ± 0.124
```

## Minimum movement-edge weight w_min (one seed)

Notebook section: *Minimum movement-edge weight `w_min`*. Answers: R1-C3, R2-C4.

```
Adjacency-only reference (no movement edges): 0.597 ± 0.122
```

```
      default  movement edges  segments with a movement edge GraphSAGE AUC-PR
w_min                                                                        
1                         554                            217    0.561 ± 0.111
2         yes             243                            147    0.572 ± 0.111
3                         153                            116    0.581 ± 0.120
4                         115                             94    0.591 ± 0.126
```

## Movement edges vs gap limit (one seed)

Notebook section: *Movement edges vs time between fixes (features unchanged: only the movement edges differ)*. Answers: R1-C3, R2-C4.

```
Days between fixes in a step: median 2, 75th pct 3, 90th pct 4
Adjacency-only reference (no movement edges): 0.597 ± 0.122
```

```
                                              movement edges  \
variant                                                        
gap <= 3 d                                               181   
gap <= 7 d                                               227   
gap <= 14 d                                              230   
gap <= 30 d (default)                                    243   
time-decayed, tau = 7 d (top-weighted edges)             243   

                                              segments with a movement edge  \
variant                                                                       
gap <= 3 d                                                              123   
gap <= 7 d                                                              143   
gap <= 14 d                                                             145   
gap <= 30 d (default)                                                   147   
time-decayed, tau = 7 d (top-weighted edges)                            147   

                                             GraphSAGE AUC-PR  
variant                                                        
gap <= 3 d                                      0.605 ± 0.092  
gap <= 7 d                                      0.573 ± 0.091  
gap <= 14 d                                     0.580 ± 0.106  
gap <= 30 d (default)                           0.572 ± 0.111  
time-decayed, tau = 7 d (top-weighted edges)    0.564 ± 0.072
```

## Movement-edge settings over five seeds (gap limit, w_min, M)

Notebook section: *Movement-edge settings over five seeds: gap limit, w_min and M (MJ-05)*. Answers: R1-C3, R2-C4.

```
Steps crossing 2+ segments: 1995; median 2 segments; share crossing more than 6: 0.3%, more than 10: 0.1%
Adjacency-only GraphSAGE (no movement edges): 0.603
```

```
                                default  movement edges GraphSAGE AUC-PR  \
setting                   value                                            
gap limit (days)          3                         181    0.601 ± 0.087   
                          7                         227    0.572 ± 0.090   
                          14                        230    0.577 ± 0.097   
                          30        yes             243    0.571 ± 0.099   
w_min                     1                         554    0.562 ± 0.109   
                          2         yes             243    0.571 ± 0.099   
                          3                         153    0.587 ± 0.116   
                          4                         115    0.602 ± 0.120   
M (max segments per step) 3                         132    0.585 ± 0.122   
                          4                         178    0.570 ± 0.116   
                          6         yes             243    0.571 ± 0.099   
                          10                        259    0.561 ± 0.091   

                                 minus adjacency-only  \
setting                   value                         
gap limit (days)          3                    -0.002   
                          7                    -0.031   
                          14                   -0.026   
                          30                   -0.032   
w_min                     1                    -0.042   
                          2                    -0.032   
                          3                    -0.016   
                          4                    -0.002   
M (max segments per step) 3                    -0.018   
                          4                    -0.034   
                          6                    -0.032   
                          10                   -0.042   

                                folds above adjacency-only  paired t-test p  
setting                   value                                              
gap limit (days)          3                         2 of 5           0.9082  
                          7                         1 of 5           0.1792  
                          14                        1 of 5           0.1519  
                          30                        1 of 5           0.1686  
w_min                     1                         0 of 5           0.1173  
                          2                         1 of 5           0.1686  
                          3                         1 of 5           0.3756  
                          4                         3 of 5           0.9460  
M (max segments per step) 3                         2 of 5           0.4072  
                          4                         1 of 5           0.0651  
                          6                         1 of 5           0.1686  
                          10                        1 of 5           0.1260
```

## Labels restricted to the telemetry years (2000-2019, 2000-2015)

Notebook section: *Telemetry-years labels: do movement edges help when deaths and telemetry overlap in time? (MJ-06)*. Answers: R2-C4, R3-C3, R4-W4.

```
 All years (main): 399 deaths, 163 positive segments, positives per fold [31, 35, 48, 32, 17]
        2000-2019: 289 deaths, 136 positive segments, positives per fold [27, 30, 37, 27, 15]
        2000-2015: 190 deaths, 103 positive segments, positives per fold [16, 22, 34, 16, 15]
```

```
                                      All years (main)  2000-2019  2000-2015
model                                                                       
GraphSAGE                                        0.571      0.531      0.475
GraphSAGE (adjacency only)                       0.603      0.559      0.524
GCN                                              0.597      0.547      0.505
GAT                                              0.588      0.537      0.510
Random forest                                    0.571      0.542      0.517
XGBoost                                          0.559      0.532      0.473
GraphSAGE (time-weighted trajectory)             0.609      0.541      0.525
Positive rate (random scorer)                    0.062      0.052      0.039
```

```
                                                                     mean diff  \
comparison                                         labels                        
GraphSAGE (adjacency only) - Random forest         All years (main)      0.033   
                                                   2000-2019             0.017   
                                                   2000-2015             0.007   
GraphSAGE (time-weighted trajectory) - GraphSAG... All years (main)      0.005   
                                                   2000-2019            -0.017   
                                                   2000-2015             0.001   
GraphSAGE - GraphSAGE (adjacency only)             All years (main)     -0.032   
                                                   2000-2019            -0.027   
                                                   2000-2015            -0.049   

                                                                    folds where first wins  \
comparison                                         labels                                    
GraphSAGE (adjacency only) - Random forest         All years (main)                 5 of 5   
                                                   2000-2019                        4 of 5   
                                                   2000-2015                        3 of 5   
GraphSAGE (time-weighted trajectory) - GraphSAG... All years (main)                 4 of 5   
                                                   2000-2019                        2 of 5   
                                                   2000-2015                        3 of 5   
GraphSAGE - GraphSAGE (adjacency only)             All years (main)                 1 of 5   
                                                   2000-2019                        1 of 5   
                                                   2000-2015                        0 of 5   

                                                                                                    per fold  
comparison                                         labels                                                     
GraphSAGE (adjacency only) - Random forest         All years (main)       [0.038, 0.023, 0.031, 0.02, 0.051]  
                                                   2000-2019             [-0.014, 0.048, 0.001, 0.031, 0.02]  
                                                   2000-2015           [-0.043, 0.077, -0.081, 0.043, 0.039]  
GraphSAGE (time-weighted trajectory) - GraphSAG... All years (main)     [0.018, 0.026, 0.021, 0.018, -0.056]  
                                                   2000-2019           [0.04, -0.012, 0.008, -0.075, -0.048]  
                                                   2000-2015           [0.008, 0.098, 0.031, -0.099, -0.034]  
GraphSAGE - GraphSAGE (adjacency only)             All years (main)  [-0.064, -0.091, 0.012, -0.005, -0.014]  
                                                   2000-2019          [-0.004, -0.04, 0.008, -0.085, -0.016]  
                                                   2000-2015         [-0.073, -0.039, -0.039, -0.08, -0.015]
```

## Spatial block size (10, 15, 20 km)

Notebook section: *Spatial block size*. Answers: R1-C5.

```
           default  blocks positives per fold      GraphSAGE  \
block (km)                                                     
10                     109              17-53  0.532 ± 0.075   
15             yes      67              17-48  0.572 ± 0.111   
20                      43               3-49  0.528 ± 0.124   

           GraphSAGE (adjacency only)            GCN  Random forest  
block (km)                                                           
10                      0.583 ± 0.088  0.612 ± 0.104  0.574 ± 0.083  
15                      0.597 ± 0.122  0.600 ± 0.127  0.572 ± 0.122  
20                      0.556 ± 0.099  0.661 ± 0.218  0.646 ± 0.225
```

## Corridor clustering of deaths vs chance

Notebook section: *Do deaths cluster along corridors? (MJ-11)*. Answers: R3-C4.

```
163 positive segments at 100 m
```

```
                                                   share of positives with a positive neighbour  \
                                                                                                  
observed                                                                                  0.693   
chance: random segments                                                                   0.232   
chance: random segments of the same length decile                                         0.386   

                                                   95th pct  \
                                                              
observed                                                NaN   
chance: random segments                               0.307   
chance: random segments of the same length decile     0.460   

                                                   p (null >= observed)  
                                                                         
observed                                                            NaN  
chance: random segments                                             0.0  
chance: random segments of the same length decile                   0.0
```

## Movement-edge redundancy with adjacency

Notebook section: *Are movement edges redundant with adjacency? (MJ-11)*. Answers: R4-M5.

```
243 movement edges vs 5637 adjacency edges
already adjacent (1 hop): 28%; within 2 hops: 65%; within 3 hops: 76%; more than 10 hops or unconnected: 14%
midpoint distance: median 4.1 km, 90th percentile 11.3 km
```

```
           edges  share with both ends positive  expected if ends unrelated  \
adjacency   5637                          0.025                       0.004   
movement     243                          0.354                       0.327   

           share of endpoints positive  
adjacency                        0.066  
movement                         0.572
```
