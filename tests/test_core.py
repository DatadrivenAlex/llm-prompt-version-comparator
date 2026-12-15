import copy, json, sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from core import calculate
SAMPLE=json.loads((Path(__file__).resolve().parents[1]/"example.json").read_text())

def test_pairs_and_missing():
    r=calculate(SAMPLE); assert r['paired_count']==2 and r['missing_ids']==['q3']; assert r['mean_improvement']==pytest.approx(.05)
def test_lower_is_better():
    d=copy.deepcopy(SAMPLE); d['direction']='lower'; assert calculate(d)['mean_improvement']==pytest.approx(-.05)
def test_no_pairs(): assert calculate({'rows':[]})['mean_improvement'] is None
def test_duplicate_id():
    d=copy.deepcopy(SAMPLE); d['rows'][1]['id']='q1'
    with pytest.raises(ValueError): calculate(d)
def test_nan_rejected():
    d=copy.deepcopy(SAMPLE); d['rows'][0]['baseline']=float('nan')
    with pytest.raises(ValueError): calculate(d)
