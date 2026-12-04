from game_intelligence_sdk import CandidateManifest, validate_candidate
m=CandidateManifest("demo","v1","agent","a"*64,"test",42)
result=validate_candidate(m,allowed_game_id="demo",allowed_version="v1",allowed_policies=frozenset({"test"}))
assert result.accepted
print(result)
