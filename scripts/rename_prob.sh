bcg_info -labels MALGORAND.bcg | sed -e '1,2d' > labels1.txt

python3 rename_prob.py

echo "rename" > labels3.ren

paste -d '+' labels1.txt labels2.txt | sed -e 's/^/"/' -e 's/+/" -> "/' -e 's/$/"/' >> labels3.ren

bcg_labels -rename -total labels3.ren MALGORAND.bcg MALGORAND_vis.bcg
