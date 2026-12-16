---
id: 20261216-greet-nobody
type: feature
title: Greet an empty name politely
home: repo
repo: hal-throwaway-demo
parent: 20261216-greeter
depends-on: []
flow: min
priority: 1
---

## Intent

An empty name should be greeted as "friend" rather than leave a dangling comma.

## Acceptance criteria

Given an empty name, When `greet` is called, Then it returns "Hello, friend".

## Must not happen

A change to any name that is not empty.

## Documentation impact

None.

## Inference use

None.
