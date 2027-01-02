
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

import {Test} from "forge-std/Test.sol";
import {Reference_pack_2_10} from "../src/generated/Reference_pack_2_10.sol";
import {Candidate_pack_2_10_1} from "../candidates/Candidate_pack_2_10_1.sol";

contract Test_pack_2_10_1 is Test {

    Reference_pack_2_10 referenceContract;
    Candidate_pack_2_10_1 candidateContract;

    function setUp() public {
        referenceContract = new Reference_pack_2_10();
        candidateContract = new Candidate_pack_2_10_1();
    }

    function testFuzz_Correctness(
        bytes2 left,
        bytes10 right
    ) public {
        bytes12 expected =
            referenceContract.pack(left, right);

        bytes12 actual =
            candidateContract.pack(left, right);

        assertEq(bytes32(expected), bytes32(actual));
    }
}
