---
id: design-decision/missingmass.io/shopsystem/shopsystem-bdd/every-system-an-adapter-reaches-through-an-api-is-a-provider-described-only-as-far-as-the-adapter-uses-it
kind: design-decision
summary: "Storage, file systems, networking, libraries, frameworks and tools are providers whose contracts an adapter spec holds, written from the adapter's side, citing a standard where one exists, run against the provider only where it is unstandardised or has surprised us, and one hop deep."
date: 2026-12-09
status: accepted
tier: judgement
source: [quote-240, quote-241, quote-242]
---

# 0187. Every system an adapter reaches through an API is a provider, described only as far as the adapter uses it

## Context

The first adapter spec to be written, the notes example's file store (b865), was blocked by decision 0148: every port operation an adapter realises uses a provider operation, and a provider is a bounded context with a contract, while the file store reaches only the machine's file system. b977 proposed to lift the rule for an adapter with no provider, treating the file system as a mechanism (0124). The person answered that anything with an API has some form of contract, that Unix even has a provider/adapter arrangement in the POSIX standards and their implementations, and that storage, file systems, networking, support libraries and frameworks each have a domain: the real problem is how far to go (quote-240, quote-241). The same question meets the LangGraph adapter of the compiled batch graph, whose providers are LangGraph and the Claude CLI.

## Decision

Every system an adapter reaches through an API is a provider: storage, a file system, networking, a support library, a framework, a command-line tool. One that no shop hosts is a third-party provider of the domain map (0143), and the adapter spec holds its contract (0148, checking r86). An adapter spec realises each port operation through provider operations with no exception, so no adapter is without a provider.

How far a provider is described:

1. From the adapter's side only. A provider's contract holds the operations the adapter uses and the outcomes it relies on, never the provider's whole API: the file store's contract of the file system is writing a file atomically, reading a file and listing a directory, not POSIX.
2. A published standard is cited, not restated. Where the provider implements a standard (POSIX, HTTP, a protocol's RFC), the contract names the standard, its version and the clause relied on; the standard is the kept contract.
3. Run against the provider only where it is unstandardised or has surprised us. Its contract's scenarios are run against the real provider (0120) for a provider with no standard behind it or one whose behaviour has broken an assumption, as the Claude CLI did (exit 0 without success, permissions dropped with --setting-sources ""); a standardised provider that has not surprised us is described and not run.
4. One hop. A provider's own providers are not described: the disk driver of a file system, the dependencies of a framework, the model behind the Claude CLI.

## Alternatives

- An adapter with no provider, the machine's resources written as mechanisms in its own lines and decisions (b977's first way, with a successor of 0148): simpler, but it calls a system with an API and a domain a mechanism and leaves the adapter's assumptions about it unchecked.
- Each provider described in full, or by its whole published API: unbounded, and it restates standards that are already kept contracts.
- Every provider's contract run against it on a schedule: evidence everywhere, at a cost that only an unstandardised or surprising provider repays.
