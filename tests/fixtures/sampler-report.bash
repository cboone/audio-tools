# Sourced by Scrut. TMPDIR belongs to the current test file.
function sampler_report() {
  local source_name="${1}" bounce_name="${2}" fractional="${3:-0}" report
  report=$(MPLBACKEND=Agg "${NULLTEST_BIN}" \
    "${TMPDIR}/${source_name}.wav" "${TMPDIR}/${bounce_name}.wav" \
    -o "${TMPDIR}/sampler.png") || return
  printf '%s\n' "${report}" | awk -v fractional="${fractional}" '
    { sub(/^ +/, "") }
    /^(integer delay|VERDICT|Every sample that lines up|mono$|ch[0-9]+$)/ ||
    (fractional && /^fractional delay/) ||
    /^(level \(rms b\/a\)|best-fit gain|correlation +:|correlation is short)/ ||
    /^(polarity inverted on|residual is exactly zero|channel counts differ)/ ||
    /^(the bounce has no counterpart|bounce channels ch)/
  '
}
