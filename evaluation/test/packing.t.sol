// This is where I will test functional correctness

// SPDX-License-Identifier: MIT
pragma solidity ^0.8.2;

import "forge-std/Test.sol"; // Standard testing foundry library found in foundry
import "../src/Candidate.sol";
import "../src/Reference.sol";

contract PackingTest is Test {
    Reference referenceContract;
    Candidate candidateContract;

    function setUp() public {
        referenceContract = new Reference();
        candidateContract = new Candidate();
    }
}
