# Contributing

This specification only works if the people who build hotspots, repeater controllers, radios and apps shape it together. All suggestions are welcome, large or small.

## Ways to help

| You want to… | Do this |
| --- | --- |
| Ask a question or float an idea | Open an [issue](https://github.com/MW0MWZ/amateur-radio-discovery/issues) |
| Add a mode, role or access key | Open a *New token* issue |
| Change how something works | Open a *Specification change* issue |
| Fix a typo or unclear wording | Open a pull request |
| Translate the documentation | Open a pull request adding `translations/<language>/` |
| Say you've implemented it | Open a pull request adding your project to the README's table |

## How changes are agreed

1. **Discuss first.** Anything that changes the record is talked through in an issue before a pull request, so implementers can say how it affects them.
2. **Pull request.** Once there is agreement, a pull request changes [SPEC.md](SPEC.md), with any docs and examples it affects, and a line in [CHANGELOG.md](CHANGELOG.md).
3. **Review.** It stays open for at least 14 days, so implementers in every time zone have a chance to comment.
4. **Merge.** Changes are merged once the comments are answered.

## The rules every change keeps

- **Old readers keep working.** New keys and tokens are fine: readers ignore what they don't know. A change that would mislead an existing reader needs a new `txtvers`, and that is a last resort.
- **Everything stays in the record.** No change may make a reader connect somewhere to understand a station.
- **International.** No country's band plan, callsign format, units or language is assumed.
- **Small.** The record must stay well under 400 bytes for a typical station.
- **Fails safe.** No change may let a record switch a transmitter on.

## New tokens and keys

A proposal for a mode, role or access key says:

- the token or key, lower-case ASCII, at most 9 characters for a key
- what it means, and its values and ranges
- who uses it: which modes, radios or networks
- an example record

## Conduct

Be kind and patient. People here come from many countries and languages, and English may not be their first. Assume good intent.
