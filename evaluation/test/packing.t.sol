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

    function test_Reference() public {
        assertEq(referenceContract.pack(0x12, 0x34), bytes2(0x1234));
    }

    function test_Candidate() public {
        assertEq(candidateContract.pack(0x12, 0x34), bytes2(0x1234));
    }

    function testFunc_Correctness(bytes1 left, bytes1 right) public {
        assertEq(
            referenceContract.pack(left, right),
            candidateContract.pack(left, right)
        );
    }
}
