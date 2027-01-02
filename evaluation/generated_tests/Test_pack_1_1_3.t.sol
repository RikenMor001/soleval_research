
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Test} from "forge-std/Test.sol";
import {Reference_pack_1_1} from "../src/generated/Reference_pack_1_1.sol";
import {Candidate_pack_1_1_3} from "../candidates/Candidate_pack_1_1_3.sol";

contract Test_pack_1_1_3 is Test {

    Reference_pack_1_1 referenceContract;
    Candidate_pack_1_1_3 candidateContract;

    function setUp() public {
        referenceContract = new Reference_pack_1_1();
        candidateContract = new Candidate_pack_1_1_3();
    }

    function testFuzz_Correctness(
        bytes1 left,
        bytes1 right
    ) public {
        bytes2 expected =
            referenceContract.pack(left, right);

        bytes2 actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }
}
