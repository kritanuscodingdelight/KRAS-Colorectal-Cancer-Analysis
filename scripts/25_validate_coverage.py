import pandas as pd

coverage = pd.read_csv("data/gene_panel_coverage.csv")
samples = pd.read_csv("data/profiled_samples.csv")
mutations = pd.read_csv("data/kras_mutations.csv")

profiled = set(coverage.loc[coverage["profiled"], "sampleId"])
expected = set(samples["sampleId"])
mutated = set(mutations["sampleId"])

print("Profiled samples:", len(profiled))
print("Unconfirmed samples:", len(expected - profiled))
print("Unexpected samples:", len(profiled - expected))
print("Mutations outside profiled cohort:", len(mutated - profiled))
print("KRAS mutation frequency:", f"{len(mutated & profiled) / len(profiled):.2%}")