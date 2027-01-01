
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract Candidate_pack_1_1_2 {

    function pack_1_1(bytes1 left, bytes1 right) internal pure returns (bytes2 result) {
    return bytes2(left) | (bytes2(right) >> 8);
}

    
    function pack(
        bytes1 left,
        bytes1 right
    ) external pure returns (bytes2) {
        return pack_1_1(left, right);
    }


}
