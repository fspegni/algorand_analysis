#!/bin/sh
INPUT=$1
OUTPUT=$2
REGEXP=$3
TMP1=`mktemp --suffix=.aut`
TMP2=`mktemp --suffix=.aut`
bcg_io -bcg $INPUT -aldebaran $TMP1
CUTS=`grep -c -E "$REGEXP" $TMP1`
head -n 1 $TMP1 | tr -d '(,)' |
   awk -v CUTS=$CUTS '{ print "des (0, " ($3 - CUTS) ", " $4 ")" }' |
   cat > $TMP2
sed '1d' $TMP1 | grep -E -v "$REGEXP" >> $TMP2
bcg_io -aldebaran $TMP2 -bcg $OUTPUT
rm -f $TMP1 $TMP2
