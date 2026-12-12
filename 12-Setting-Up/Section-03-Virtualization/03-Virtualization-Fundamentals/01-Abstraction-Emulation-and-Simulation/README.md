# Abstraction, simulation and emulation

[Section 3 learning library](../../README.md) · [Original lesson](../../../03-Virtualization.md)

Original supplemental training, December 12, 2026. Procedures are optional and unexecuted, for owned disposable lab systems only. Examples use supported versions and do not require weakening existing security controls.

## Definitions
Abstraction exposes a simpler logical interface while hiding implementation details. A filesystem gives named files rather than physical disk sectors; a virtual NIC gives a guest a network device instead of direct access to the host adapter. Virtualization allocates usable virtual resources backed by a real system. Emulation imitates a hardware/software interface, possibly translating instructions across architectures. Simulation models behavior to study outcomes and need not execute original guest code.

| Concept | Example | What is actually executed |
|---|---|---|
| Virtualization | x86 Linux guest on x86 host | Guest code, often directly on compatible CPU |
| Emulation | ARM guest on x86 using a suitable emulator | Translated instructions and modeled devices |
| Simulation | Queueing model of CPU workloads | Mathematical model, not original OS |
| Abstraction | Logical disk | Interface backed by storage mapping |

Virtualization and emulation coexist: hypervisors may emulate a disk controller while executing most guest CPU instructions directly. An emulator is not necessarily slower for every operation, and a simulator does not prove actual deployment behavior.

## Setup and practical example
No installation needed beyond an existing Python interpreter. Use a synthetic resource scheduler simulation to understand contention:
```python
capacity = 4
requests = {"Linux": 2, "Windows": 3}
total = sum(requests.values())
print("Requested:", total)
print("Capacity:", capacity)
print("Over capacity:", total > capacity)
```

Expected Requested: 5, Capacity: 4, Over capacity: True. A dictionary maps workloads to demand; sum totals values; > compares. This simplified model is not a real CPU scheduler or a performance prediction. Change the fictional requests to see how the result changes. To observe actual virtualization, run lscpu and free -h inside an existing Linux guest. To explore emulation, consult the supported architecture options of QEMU; do not install a new emulator for this lesson.

## Why it matters
A logical interface simplifies deployment but does not remove physical constraints, hardware compatibility, security boundaries or failure domains. Cloud elasticity requires available infrastructure and scheduling. A real compatibility issue may remain invisible to a simulator.

## Review
Can a VM detect its virtual devices? Yes. Does emulation always use a different architecture? No, device emulation also occurs on matching architectures. Is every abstraction a hypervisor? No.

## References
- [IBM virtualization](https://www.ibm.com/think/topics/virtualization)
- [Oracle virtualization concepts](https://www.oracle.com/virtualization/virtualization-explained/)
- [VirtualBox introduction](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/Introduction.html)
