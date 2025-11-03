from func_adl_servicex_xaodr25 import FuncADLQueryPHYSLITE
from servicex import deliver, dataset

query_base = FuncADLQueryPHYSLITE()


# fmt: off
jets_per_event = (query_base
    .Select(lambda e: e.Jets().Where(lambda j: (j.pt() / 1000 > 30)))
    .Select(lambda jets: {
        'pt': jets.Select(lambda j: j.pt() / 1000),
        'eta': jets.Select(lambda j: j.eta()),
        'phi': jets.Select(lambda j: j.phi()),
    })
)
# fmt: on

spec = {
    "Sample": [
        {
            "Name": "func_adl_xAOD_simple",
            "Dataset": dataset.FileList(
                [
                    "root://eospublic.cern.ch//eos/opendata/atlas/rucio/mc20_13TeV/DAOD_PHYSLITE.37622528._000013.pool.root.1",  # noqa: E501
                ]
            ),
            "Query": jets_per_event,
        }
    ]
}
files = deliver(spec)
