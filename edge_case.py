import gpt, claude
args=([(3,3)],0,10,5)
print('GPT:',gpt.earliest_gap(*args))
print('Claude:',claude.earliest_gap(*args))
assert gpt.earliest_gap(*args)==3
assert claude.earliest_gap(*args)==0
