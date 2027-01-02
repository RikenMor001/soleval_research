
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Test} from "forge-std/Test.sol";
import {Reference_pack_2_22} from "../src/generated/Reference_pack_2_22.sol";
import {Candidate_pack_2_22_4} from "../candidates/Candidate_pack_2_22_4.sol";

contract Test_pack_2_22_4 is Test {

    Reference_pack_2_22 referenceContract;
    Candidate_pack_2_22_4 candidateContract;

    function setUp() public {
        referenceContract = new Reference_pack_2_22();
        candidateContract = new Candidate_pack_2_22_4();
    }

    function testFuzz_Correctness(
        bytes2 left,
        bytes22 right
    ) public {
        bytes24 expected =
            referenceContract.pack(left, right);

        bytes24 actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }
}
