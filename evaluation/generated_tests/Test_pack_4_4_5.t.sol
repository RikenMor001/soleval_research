
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Test} from "forge-std/Test.sol";
import {Reference_pack_4_4} from "../src/generated/Reference_pack_4_4.sol";
import {Candidate_pack_4_4_5} from "../candidates/Candidate_pack_4_4_5.sol";

contract Test_pack_4_4_5 is Test {

    Reference_pack_4_4 referenceContract;
    Candidate_pack_4_4_5 candidateContract;

    function setUp() public {
        referenceContract = new Reference_pack_4_4();
        candidateContract = new Candidate_pack_4_4_5();
    }

    function testFuzz_Correctness(
        bytes4 left,
        bytes4 right
    ) public {
        bytes8 expected =
            referenceContract.pack(left, right);

        bytes8 actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }
}
