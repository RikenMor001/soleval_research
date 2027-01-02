
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Test} from "forge-std/Test.sol";
import {Reference_pack_2_2} from "../src/generated/Reference_pack_2_2.sol";
import {Candidate_pack_2_2_5} from "../candidates/Candidate_pack_2_2_5.sol";

contract Test_pack_2_2_5 is Test {

    Reference_pack_2_2 referenceContract;
    Candidate_pack_2_2_5 candidateContract;

    function setUp() public {
        referenceContract = new Reference_pack_2_2();
        candidateContract = new Candidate_pack_2_2_5();
    }

    function testFuzz_Correctness(
        bytes2 left,
        bytes2 right
    ) public {
        bytes4 expected =
            referenceContract.pack(left, right);

        bytes4 actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }
}
