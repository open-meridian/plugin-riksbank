# Changelog

## 0.1.0

SDK 0.38.0, contract 31: runs on a core of contract 31, which refuses older plugins.

- **A range's last day:** a want ending just before midnight in Stockholm no longer asks for the day after it (its bounds are read in whole seconds, never through a float).
- **The bonds' recorded values:** the 2, 5, 7 and 10-year bond yields committed for sample data and the tests are synthetic, laid out as the API answers, as the Treasury bills' are; the Riksbank names Refinitiv as their source.
- **Treasury bills:** the 1, 3 and 6-month Treasury bills' yields in `riksbank_curves`, on a record of their own (`riksbank:SE TB`), served, not kept, as the bonds are: a simple yield on actual/360, the price being the face value divided by 1 + yield × days/360, the Debt Office's convention for a bill.

On open-meridian 0.36.0, contract 30. One plugin for the Riksbank's SWEA and
SWESTR APIs.

- **`riksbank_rates`** (push and pull): SWESTR, a daily `fixing` with its
  volume (SEK millions, recorded as kronor) and transactions, and its
  published time; its 1-week and 1, 2, 3 and 6-month averages, each an
  `average`; the SWESTR index, an `index_level` based 1 September 2021 = 100;
  the policy rate, a `fixing`. Actual/360 simple, as SWESTR's framework states
  it; the policy rate's the plugin's statement. SWESTR's 12.5th and 87.5th
  percentiles are not carried: the contract's percentile is a whole number.
- **`riksbank_curves`** (pull only, served, not kept): the 2, 5, 7 and 10-year
  government bonds' yields, `benchmark_yield` points, annual on 30E/360, the
  plugin's statement of the Debt Office's convention. Refinitiv-sourced: their
  answers are never kept in the plugin's storage, their rows name no raw
  record, and the dataset's terms carry the clause for the deployment admin's
  licence.
- **`riksbank_fx`** (push and pull): the daily rates against the krona, each
  the `close` price of the currency's cash instrument in kronor. The push
  reads every currency's latest in one request; a want reads only the
  currencies it names.
- **Within the API's anonymous limit:** one request at a time, 13 seconds
  apart, some 216 a day on the hourly check.
- **No record minted.**
- **Terms in words** (`declared.TERMS`), SWESTR's conditions among them.
- **Pages:** the data role's Connection (with Sources) and Datasets (with
  Records).
- **Sample data:** the Riksbank's answers as received on 2026-11-19.

SDK 0.37.0: waits for a lost sidecar; its storage is read once registered,
on an instance run as shards or with a standby pod the shard's own folder.

SDK 0.37.1: a raw record kept from two threads at once waits instead of being dropped.
