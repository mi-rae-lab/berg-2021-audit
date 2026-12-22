import Berg
import Lean.Util.CollectAxioms

open Lean Elab Command Meta

-- Query theorem values in the compiled environment, including constants used in their types.
run_cmd do
  let db ← getEnv
  let names ← IO.FS.lines "roots.txt"
  let mut observed := #[]
  for (key, entry) in db.constants do
    if key.getPrefix == `Berg && entry.isTheorem && !key.isInternal then
      observed := observed.push key.toString
  unless names.toList.mergeSort == observed.toList.mergeSort do
    throwError "Root inventory mismatch {observed}"
  for qual in names do
    let key := qual.toName
    let some (.thmInfo th) := db.find? key | throwError "Expected theorem {key}"
    let refs := (th.type.getUsedConstants ++ th.value.getUsedConstants).toList.map (·.toString)
    let axiomsUsed := ((← collectAxioms key).map (·.toString)).toList.mergeSort
    liftTermElabM do
      let signature ← ppExpr th.type
      IO.println <| Json.compress <| Json.mkObj [
        ("root", toJson qual), ("type", toJson signature.pretty),
        ("axioms", toJson axiomsUsed), ("direct", toJson refs.eraseDups.mergeSort)]
